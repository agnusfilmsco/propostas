# Padrão Imersivo · propostas e tabelas da Agnus

Padrão oficial desde 08/12/2026 (primeiro uso: AVDN Sports, tabela 2027; depois Aust Capital, ORÇ #2026606).

Página de rolagem imersiva: showreel em tela cheia que toca sozinho, ticker, manifesto que acende palavra por palavra,
diferenciais, como funciona, pacotes com o valor de cada item e total, avulsos (opcional), condições e convite final.
Títulos e textos aparecem palavra por palavra e os blocos sobem ao rolar, descendo e subindo (também com "reduzir movimento" ligado no celular, só com fade). Caixas com cores por pacote (cinza, areia, marrom, laranja, escuro),
hover/toque nas caixas. `?pdf=1` mostra tudo estático para gerar o PDF em uma página.

## Como gerar
1. Copie `exemplo-proposta.json` (proposta com opções) ou `exemplo-tabela.json` (tabela com pacotes, avulsos e projeção anual).
2. Edite os textos e valores. Itens: `["Nome", valor, quantidade?]`. O total é a soma.
3. `python3 modelo-imersivo/build.py meu.json <cliente-numero>/index.html`

## Campos opcionais
- `rotulo`, `ano`, `preparada`: textos do topo ("Proposta comercial · 2026", "Proposta preparada para").
- `unidade: {n, nome, plural}`: mostra "Total por torneio" e a projeção "R$ X em 11 torneios".
- `hoje`: caixa escura "Como está hoje".
- `pacotesLabel`, `pacotesLead`, `pacotesNota`; em cada pacote `rotulo` ("Opção 1"), `best` (selo), `rodape` ("R$ 562,50 por vídeo").
- `avulsos`, `avulsosTitulo`: tabela de serviços avulsos.
- `validade`.

## Blocos extras (desde 15/12/2026, primeiro uso: agnus-inside/)
- `ordem`: lista com a ordem dos blocos depois do manifesto. Padrão: difs, proc, packs, avulsos, conds.
  Opções: `difs`, `troca`, `numeros`, `proc`, `packs`, `avulsos`, `conds`, `formulario`, `perguntas`.
- `troca`: "Antes → Com a Agnus" (`linhas: [[antes, depois]]`, `de`, `para`).
- `numeros`: 4 números grandes coloridos (`itens: [[número, texto]]`).
- `formulario`: lista de espera/inscrição. Grava no Supabase (`supabaseUrl` + `supabaseKey`, função `le_inscrever`,
  SQL em `agnus-inside/_servidor/lista-espera.sql`); sem chave, envia por e-mail (FormSubmit para `email`) e, se falhar, abre o e-mail do aparelho.
- `perguntas`: perguntas frequentes em sanfona.
- `hoje.valor` aceita texto (ex.: "3 vagas"); `cta.link` com "#..." vira botão para a própria página.
- `difs`, `proc`, `pacotes`, `condicoes` são opcionais.
