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
> Work is planned as vertical slices in features.json, each with acceptance criteria and a passes flag,
> and Playwright tests the main journey in a real browser. My job is scoping, steering and reviewing."

## Linha do tempo

| Min | O que você faz | Prompt / comando |
|---|---|---|
| 0–5 | Cola o problema e deixa o agente te sabatinar. Responde cada rodada; quando a decisão for de produto, pergunta ao entrevistador. **No máximo 2 rodadas** | `/grill-with-docs <problema>` |
| 5–8 | Na mesma conversa, transforma as respostas em spec e fatias. Diz em voz alta os cortes (MUST/SHOULD/WON'T) | `/spec Use the grilling answers.` |
| 8–10 | Lê o `SPEC.md` e o `features.json` em voz alta e ajusta a ordem das fatias (a mais arriscada primeiro, a demo sempre funcionando) | "Swap S2 and S3; S2 is a SHOULD." |
| 10–38 | Uma fatia por vez. Enquanto o agente trabalha, narre os trade-offs. Leia o diff de cada fatia antes do commit | `/slice` (repetir) |
| 38–45 | Revisão e QA em paralelo; pede os edge cases do domínio (dinheiro, concorrência, idempotência) | `/wrap` |
| 45–50 | Demo da jornada no navegador + resumo | ver "Fechamento" |

**Regra de corte:** se aos 30 min a jornada principal ainda não estiver de ponta a ponta, corte as SHOULD
e diga isso em voz alta. É melhor uma jornada completa e testada do que três pela metade.

## O grill no tempo da entrevista

`/grill-with-docs` junta duas skills do mattpocock: `grilling` faz perguntas em rodadas, cada uma com
uma resposta recomendada, e `domain-modeling` grava o vocabulário em `GLOSSARY.md` e as decisões difíceis
de reverter em `docs/adr/` enquanto a conversa acontece.

- **Por que usar:** mostra Planning & Scoping e AI Collaboration logo no começo. O agente aponta as
  ambiguidades, você decide, e o entrevistador vê as decisões virarem arquivos no repositório.
- **Responder rápido:** "Yes to Q1, Q3. Q2: no, single currency (USD). Q4: ask later." Cada "yes" aceita a recomendação.
- **Envolver o entrevistador:** "The agent is asking whether a declined transaction should count against
  the limit. What would you expect?"
- **Cortar a tempo:** a skill quer esvaziar todas as perguntas abertas, mas em 50 min não dá. Depois
  de 2 rodadas: "Enough grilling: treat the open questions as assumptions." Em seguida, `/spec` **na mesma
  conversa**, porque a maioria das respostas fica só no contexto, não nos arquivos.
- **Ensaie** com os prompts do fim deste arquivo, para saber quantas perguntas cada rodada costuma trazer.

## Falas úteis enquanto o agente trabalha

- "I'm scoping this to X because the core journey is Y; Z is a follow-up."
- "I keep business rules in the service layer so REST and GraphQL can't diverge."
- "Amounts are integer cents; the debit is a conditional UPDATE, so two concurrent requests can't overdraw."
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
| Agente perdido | `/clear` e depois "Read docs/features.json and docs/PROGRESS.md, then continue S<n>." |
| Pouco tempo | Corte escopo, garanta a demo e diga o que ficou de fora e por quê |

## Fechamento (2 min)

> "We built <journey>. It's covered by <n> backend tests and an e2e test. Key decisions: <2–3>.
> Production gaps I'd close next: auth, Postgres + migrations, idempotency store, observability.
> If I had another hour: <next slice>."

## Prompts para ensaiar (cronometre cada um)

1. Contas com saldo e transações de crédito/débito, sem saldo negativo
2. Pedidos de reembolso de despesas com fluxo de aprovação (submitted → approved/rejected)
3. Cartões corporativos com limite mensal e transações recusadas quando passam do limite
4. Orçamento por time com alertas quando o gasto passa de 80%
5. Transferências entre contas com idempotência

Depois de cada ensaio, anote onde o agente errou e **melhore o harness** (AGENTS.md, skill ou teste de arquitetura).
