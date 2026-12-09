# Playbook da entrevista (50 min)

> Roteiro para você, não para o agente. As falas e os prompts estão em inglês porque a entrevista é em inglês.

## Véspera (checklist)

- [ ] `make setup` e depois `make verify` verdes em um terminal limpo
- [ ] Claude Code logado; modelo escolhido; modo de permissão decidido (recomendo `acceptEdits`, porque os comandos do harness já estão liberados em `.claude/settings.json`)
- [ ] `git status` limpo, com o harness commitado
- [ ] Notificações desligadas, fonte do terminal/editor ampliada para compartilhar a tela
- [ ] Abas prontas: `localhost:3000`, `localhost:8080/docs`, `localhost:8080/graphql`
- [ ] Dois terminais: um com `make dev`, outro com o Claude Code
- [ ] Este playbook aberto em outra tela

## Antes de começar (nos 5 min de apresentação)

1. Crie a branch da entrevista: `git switch -c entrevista harness-setup`
2. Num terminal, suba os servidores: `make dev`
3. Em outro terminal, abra o Claude Code na raiz do repositório: `claude`
4. Deixe o navegador aberto em `http://localhost:3000`.
5. Em até 2 minutos, apresente o harness com a fala abaixo.

## Abertura (até 2 min dos 5 de apresentação)

> "Before we start, a quick tour of how I set up my environment so the agent can work autonomously.
> AGENTS.md is a short map: commands, layer rules, definition of done. There is a reference vertical slice
> (messages) that the agent copies. Quality is enforced, not requested: a hook formats every edit, and when
> the agent stops, `make check` runs (lint, types, tests, architecture rules) and sends failures back to it.
> For the process I use Matt Pocock's public skills, unchanged: grill-with-docs to interrogate the problem,
> to-spec and to-tickets to turn it into a spec and tracer-bullet tickets, and implement, which drives TDD
> and a two-axis code review for each ticket. My harness is the sensors around that flow, plus Playwright
> for the main journey in a real browser. My job is scoping, steering and reviewing."

## Roteiro passo a passo

São **4 skills**, nesta ordem: `/grill-with-docs` → `/to-spec` → `/to-tickets` → `/implement` (uma vez por ticket).
O que mais importa: os passos 1 a 3 ficam na **mesma conversa**, e você limpa o contexto antes de cada ticket.

### Passo 1 · 0–5 min · Entender o problema

- **Digite:** `/grill-with-docs <cole o enunciado>`
- **Faça:** o agente pergunta em rodadas, cada pergunta numerada e com uma resposta recomendada.
  Responda numa linha só: "Yes to Q1, Q3. Q2: no auth for the MVP. Q4: ask later." Cada "yes" aceita a recomendação.
- **Pergunta de produto:** devolva ao entrevistador: "The agent is asking whether someone on the waitlist
  should get a spot automatically when one opens. What would you expect?"
- **Termina quando:** depois da 2ª rodada, você digita "Enough grilling: treat the open questions as assumptions."
  A skill quer responder todas as perguntas, mas em 50 minutos isso não cabe.
- **Resultado:** as decisões ficam na conversa, os termos em `GLOSSARY.md` e as decisões difíceis de reverter em `docs/adr/`.
- **Por que usar:** mostra Planning & Scoping e AI Collaboration logo no começo. O agente aponta as
  ambiguidades, você decide, e o entrevistador vê as decisões virarem arquivos no repositório.

### Passo 2 · 5–7 min · Escrever a spec (mesma conversa, **sem `/clear`**)

- **Digite:** `/to-spec`
- **Ele pergunta:** se as fronteiras de teste (seams) estão certas. Responda: "Yes: service functions and the
  GraphQL operations the UI uses."
- **Faça:** diga em voz alta o que ficou fora de escopo e por quê.
- **Resultado:** `.scratch/<feature>/spec.md` com problema, solução, histórias de usuário, decisões e fora de escopo.
- **Por que sem `/clear`:** a maioria das respostas do grill existe só na conversa, não nos arquivos.

### Passo 3 · 7–10 min · Quebrar em tickets (mesma conversa)

- **Digite:** `/to-tickets`
- **Ele mostra:** a lista de tickets, cada um com os tickets que o bloqueiam, e pergunta se a granularidade está certa.
- **Faça:** ajuste a ordem se precisar (o mais arriscado primeiro, a demo sempre funcionando) e diga "Approved".
- **Resultado:** `.scratch/<feature>/issues/01-….md`, `02-….md` e assim por diante, cada um com critérios de aceite
  e `**Status:** ready-for-agent`.

### Passo 4 · 10–40 min · Construir, um ticket por vez

1. **Digite** `/clear`. O hook de início de sessão mostra o próximo ticket:
   `Next ticket: /implement .scratch/<feature>/issues/01-….md`
2. **Digite** o `/implement` que o hook mostrou.
3. **O agente:** escreve um teste que falha, implementa até passar e repete. O hook roda o `make check` sozinho.
   Quando fica verde, marca o ticket como `done`, commita e chama o `/code-review`.
4. **Ele pergunta:**
   - quais seams testar → "The seams agreed in the spec."
   - o ponto fixo do review → `HEAD~1` (o commit anterior ao do ticket).
5. **Você:** narra os trade-offs (ver "Falas úteis") e lê o review, que vem em dois eixos: **Standards** (segue os
   padrões do repo?) e **Spec** (faz o que o ticket pediu?).
6. **Repita** a partir do `/clear` para o próximo ticket.

**Regra de corte:** se aos 30 min a jornada principal ainda não estiver de ponta a ponta, pule os tickets
que não são dela e diga isso em voz alta. É melhor uma jornada completa e testada do que três pela metade.

### Passo 5 · 40–45 min · Conferir

- **Terminal:** `make verify` (lint, tipos, testes e Playwright).
- **Navegador:** faça a jornada principal em `localhost:3000`, do jeito que vai mostrar na demo.

### Passo 6 · 45–50 min · Demo

- Mostre a jornada no navegador e feche com a fala de "Fechamento": o que foi feito, as decisões principais
  e o que falta para produção.

## Falas úteis enquanto o agente trabalha

- "I'm scoping this to X because the core journey is Y; Z is a follow-up."
- "I keep business rules in the service layer so REST and GraphQL can't diverge."
- "Every rule has an error code and a test at its exact boundary, so the edge case is proven, not assumed."
- "I'm reading the diff before committing: checking the rule, the error code and the test for the edge case."
- "The check hook caught X; that's the point of the harness: the agent fixes it before I even review."

## Como dirigir o agente

- O prompt diz **o quê + critério de aceite + restrição**: "Add X. Done when tests cover A and B. Don't touch Y."
- Corrija cedo: se o plano estiver errado, interrompa (Esc) e redirecione em uma frase.
- Depois de 2 correções sem sucesso: `/clear` e reescreva o prompt, em vez de insistir.
- Não aceite código que você não consegue explicar. O entrevistador vai perguntar "what does this do?".

## Recuperação

| Sintoma | Ação |
|---|---|
| O hook bloqueia em loop | Leia a falha você mesmo; se for ambiente, rode `make check` no terminal e corrija o rumo |
| Servidor caiu / porta ocupada | `make dev` de novo; `make reset-db` se o banco ficou inconsistente |
| Schema GraphQL mudou e o front quebrou | `make codegen` |
| Agente perdido | `/clear` e depois `/implement <ticket atual>`; o hook de início de sessão mostra qual é |
| Bug difícil | `/diagnosing-bugs`: ele monta um comando que reproduz o bug antes de mexer no código |
| Pouco tempo | Corte escopo, garanta a demo e diga o que ficou de fora e por quê |

## Fechamento (2 min)

> "We built <journey>. It's covered by <n> backend tests and an e2e test. Key decisions: <2–3>.
> Production gaps I'd close next: auth, Postgres + migrations, observability.
> If I had another hour: <next ticket>."

## Prompts para ensaiar (cronometre cada um)

Cronometre cada passo do roteiro. Assim você descobre quantas perguntas cada rodada do grill costuma trazer
e quanto tempo um `/implement` leva com o `/code-review` no fim.

1. Inscrição em eventos com número máximo de vagas e lista de espera
2. Pedidos de férias com fluxo de aprovação (submitted → approved/rejected)
3. Reserva de salas de reunião sem conflito de horário
4. Quadro de tarefas com status e só as transições válidas (todo → doing → done)
5. Empréstimo de livros com prazo de devolução e limite de livros por pessoa

Depois de cada ensaio, rode `/retro` **na mesma sessão** e leve ao harness o que fizer sentido: um check
automático ou teste de arquitetura para erro mecânico, uma linha em `docs/CONVENTIONS.md` para questão de julgamento.
