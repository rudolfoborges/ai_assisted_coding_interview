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

## Abertura (até 2 min dos 5 de apresentação)

> "Before we start, a quick tour of how I set up my environment so the agent can work autonomously.
> AGENTS.md is a short map: commands, layer rules, definition of done. There is a reference vertical slice
> (messages) that the agent copies. Quality is enforced, not requested: a hook formats every edit, and when
> the agent stops, `make check` runs (lint, types, tests, architecture rules) and sends failures back to it.
> For the process I use Matt Pocock's public skills, unchanged: grill-with-docs to interrogate the problem,
> to-spec and to-tickets to turn it into a spec and tracer-bullet tickets, and implement, which drives TDD
> and a two-axis code review for each ticket. My harness is the sensors around that flow, plus Playwright
> for the main journey in a real browser. My job is scoping, steering and reviewing."

## Linha do tempo

| Min | O que você faz | Prompt / comando |
|---|---|---|
| 0–5 | Cola o problema e deixa o agente te sabatinar. Responde cada rodada; quando a decisão for de produto, pergunta ao entrevistador. **No máximo 2 rodadas** | `/grill-with-docs <problema>` |
| 5–7 | Na mesma conversa, gera a spec em `.scratch/<feature>/spec.md`. Confirma as fronteiras de teste (seams) que ele propõe e diz em voz alta o que ficou fora de escopo | `/to-spec` |
| 7–10 | Ainda na mesma conversa, quebra a spec em tickets. Ajusta granularidade e ordem (o mais arriscado primeiro, a demo sempre funcionando) e aprova | `/to-tickets` |
| 10–40 | Um ticket por vez: limpa o contexto e implementa. O agente faz TDD, roda o check, commita e chama o `/code-review`. Narre os trade-offs e leia o review | `/clear` e depois `/implement .scratch/<feature>/issues/01-....md` |
| 40–45 | Confere tudo e a jornada no navegador | `make verify` |
| 45–50 | Demo da jornada no navegador + resumo | ver "Fechamento" |

**Regra de corte:** se aos 30 min a jornada principal ainda não estiver de ponta a ponta, pule os tickets
que não são dela e diga isso em voz alta. É melhor uma jornada completa e testada do que três pela metade.

## O grill no tempo da entrevista

`/grill-with-docs` junta duas skills do mattpocock: `grilling` faz perguntas em rodadas, cada uma com
uma resposta recomendada, e `domain-modeling` grava o vocabulário em `GLOSSARY.md` e as decisões difíceis
de reverter em `docs/adr/` enquanto a conversa acontece.

- **Por que usar:** mostra Planning & Scoping e AI Collaboration logo no começo. O agente aponta as
  ambiguidades, você decide, e o entrevistador vê as decisões virarem arquivos no repositório.
- **Responder rápido:** "Yes to Q1, Q3. Q2: no auth for the MVP. Q4: ask later." Cada "yes" aceita a recomendação.
- **Envolver o entrevistador:** "The agent is asking whether someone on the waitlist should get a spot
  automatically when one opens. What would you expect?"
- **Cortar a tempo:** a skill quer esvaziar todas as perguntas abertas, mas em 50 min não dá. Depois
  de 2 rodadas: "Enough grilling: treat the open questions as assumptions." Em seguida, `/to-spec` **na mesma
  conversa**, porque a maioria das respostas fica só no contexto, não nos arquivos.

## Onde o fluxo para e espera você

Cada parada mostra colaboração, mas custa tempo. Tenha a resposta pronta:

| Skill | O que ela pergunta | Resposta rápida |
|---|---|---|
| `/to-spec` | Se as fronteiras de teste (seams) estão certas | "Yes: service functions and the GraphQL operations the UI uses." |
| `/to-tickets` | Granularidade, bloqueios, juntar ou dividir tickets | "Approved" ou um ajuste em uma frase |
| `/tdd` (dentro do `/implement`) | Quais seams testar antes do primeiro teste | "The seams agreed in the spec." |
| `/code-review` (no fim do `/implement`) | O ponto fixo do diff | `HEAD~1` (o commit anterior ao do ticket) |
- **Ensaie** com os prompts do fim deste arquivo, para saber quantas perguntas cada rodada costuma trazer.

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

1. Inscrição em eventos com número máximo de vagas e lista de espera
2. Pedidos de férias com fluxo de aprovação (submitted → approved/rejected)
3. Reserva de salas de reunião sem conflito de horário
4. Quadro de tarefas com status e só as transições válidas (todo → doing → done)
5. Empréstimo de livros com prazo de devolução e limite de livros por pessoa

Depois de cada ensaio, rode `/retro` **na mesma sessão** e leve ao harness o que fizer sentido: um check
automático ou teste de arquitetura para erro mecânico, uma linha em `docs/CONVENTIONS.md` para questão de julgamento.
