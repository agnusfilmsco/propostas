-- Agnus Films · Lista de espera das landing pages (ex.: Agnus Inside)
-- Rode uma vez no Supabase "agnus-os" (SQL Editor → New query → colar → Run).
-- Pode rodar de novo sem perder nada.
-- Quem se inscreve só consegue GRAVAR. Ninguém lê pela internet:
-- as inscrições aparecem no Table Editor do Supabase (tabela lista_espera).

create table if not exists public.lista_espera (
  id        bigserial primary key,
  origem    text not null,
  dados     jsonb not null,
  status    text not null default 'nova',   -- nova, em análise, conversa marcada, aprovada, recusada
  criado_em timestamptz not null default now()
);
create index if not exists lista_espera_origem on public.lista_espera (origem, criado_em desc);

alter table public.lista_espera enable row level security;
revoke all on public.lista_espera from anon, authenticated;

create or replace function public.le_inscrever(origem text, dados jsonb)
returns boolean
language plpgsql security definer set search_path = public as $$
begin
  if origem is null or length(origem) > 120 then raise exception 'origem invalida'; end if;
  if jsonb_typeof(dados) <> 'object' or length(dados::text) > 8000 then raise exception 'dados invalidos'; end if;
  -- limite simples contra abuso: no máximo 200 inscrições por origem por dia
  if (select count(*) from public.lista_espera l where l.origem = le_inscrever.origem and l.criado_em > now() - interval '1 day') > 200 then
    raise exception 'limite diario';
  end if;
  insert into public.lista_espera (origem, dados) values (left(origem,120), dados);
  return true;
end $$;

revoke all on function public.le_inscrever(text, jsonb) from public;
grant execute on function public.le_inscrever(text, jsonb) to anon, authenticated;
