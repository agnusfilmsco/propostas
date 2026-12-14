-- Agnus Films · Pré-produção ao vivo
-- Rode uma vez no Supabase "agnus-os" (SQL Editor → New query → colar → Run).
-- Pode rodar de novo sem perder nada.
-- Guarda o que o time marca nas páginas de pré-produção (status, take bom,
-- anotações, checklist e textos editados), para todos verem o mesmo pelo link.

create table if not exists public.pre_estado (
  pagina text not null,
  campo  text not null,
  valor  text,
  por    text,
  em     timestamptz not null default clock_timestamp(),
  primary key (pagina, campo)
);

create table if not exists public.pre_historico (
  id     bigserial primary key,
  pagina text not null,
  campo  text not null,
  valor  text,
  por    text,
  em     timestamptz not null default clock_timestamp()
);
create index if not exists pre_historico_pagina on public.pre_historico (pagina, em desc);

-- Ninguém acessa as tabelas direto: só pelas duas funções abaixo.
alter table public.pre_estado enable row level security;
alter table public.pre_historico enable row level security;
revoke all on public.pre_estado, public.pre_historico from anon, authenticated;

-- Lê o estado da página (tudo, ou só o que mudou depois de "desde").
create or replace function public.pre_ler(p text, desde timestamptz default null)
returns table (campo text, valor text, por text, em timestamptz)
language sql stable security definer set search_path = public as $$
  select e.campo, e.valor, e.por, e.em
  from public.pre_estado e
  where e.pagina = p and (desde is null or e.em > desde)
  order by e.em;
$$;

-- Grava uma lista de mudanças: [[campo, valor, por], ...]. valor null = apagar.
create or replace function public.pre_gravar(p text, ops jsonb)
returns timestamptz
language plpgsql security definer set search_path = public as $$
declare
  o jsonb;
  agora timestamptz := clock_timestamp();
  c text;
begin
  if p !~ '^[a-z0-9-]{2,60}$' then raise exception 'pagina invalida'; end if;
  if jsonb_typeof(ops) <> 'array' or jsonb_array_length(ops) > 300 then raise exception 'ops invalido'; end if;
  if (select count(*) from public.pre_estado where pagina = p) > 3000 then raise exception 'limite da pagina'; end if;
  for o in select value from jsonb_array_elements(ops) loop
    c := left(o->>0, 80);
    if c is null or c !~ '^[a-z]\.[A-Za-z0-9._-]{1,70}$' then continue; end if;
    insert into public.pre_estado (pagina, campo, valor, por, em)
      values (p, c, left(o->>1, 4000), left(o->>2, 40), agora)
      on conflict (pagina, campo) do update
        set valor = excluded.valor, por = excluded.por, em = excluded.em;
    insert into public.pre_historico (pagina, campo, valor, por, em)
      values (p, c, left(o->>1, 4000), left(o->>2, 40), agora);
  end loop;
  return agora;
end $$;

revoke all on function public.pre_ler(text, timestamptz) from public;
revoke all on function public.pre_gravar(text, jsonb) from public;
grant execute on function public.pre_ler(text, timestamptz) to anon, authenticated;
grant execute on function public.pre_gravar(text, jsonb) to anon, authenticated;
