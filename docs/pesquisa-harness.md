# Pesquisa: harness para a entrevista "AI Coding Onsite" da Brex

> Objetivo: montar, **antes** da entrevista, um ambiente (harness) em que um agente de código
> (Claude Code / Cursor) consiga construir um MVP full-stack quase sozinho em 50 minutos,
> enquanto você planeja, dirige, revisa e comunica.

---

## 1. O que o desafio realmente pede

Formato: 5 min de apresentação/preparação → **50 min construindo com IA** → 5 min de perguntas.
Tarefa: construir um MVP "o mais próximo possível de produção" (DB + REST/GraphQL + UI).

Critérios de avaliação e o que o harness precisa entregar para cada um:

| Critério | O que o harness precisa ter |
|---|---|
| **Planning & Scoping** | Template de SPEC com MUST/SHOULD/WON'T e uma lista de features em fatias verticais |
| **AI Collaboration** | Fluxo ensaiado: plan mode → aprovar → executar fatia → ler diff → corrigir o rumo |
| **Harness Design** | `CLAUDE.md`/`AGENTS.md` curto, comandos de verificação, hooks, skills e subagentes **já prontos e explicáveis** |
| **Product Thinking & Taste** | Componentes de UI e padrões de UX prontos (estado vazio, loading, erro, toasts) para o agente reaproveitar |
| **Backend & Frontend** | Camadas fixas (model → repo → service → API → UI) e uma fatia de exemplo completa para o agente copiar |
| **Code Quality & Tests** | Um único `make check` (lint + typecheck + testes) rodando automaticamente, mais um smoke test E2E |
| **Communication** | Roteiro de narração e um momento de demo no fim |

**Ponto-chave:** "Harness Design" é um critério explícito. O harness não é só ferramenta, é
parte da nota. Use os 5 minutos iniciais para mostrá-lo ("é assim que preparei o ambiente
para o agente rodar sozinho").

---

## 2. O que diz o estado da arte

### 2.1 Modelo mental: Agente = Modelo + Harness (Böckeler / martinfowler.com)

- **Guias (feedforward):** orientam o agente *antes* de agir. Exemplos: `AGENTS.md`, skills, convenções, exemplos.
- **Sensores (feedback):** observam *depois* que o agente age e permitem que ele se corrija. Exemplos: testes, linters, typecheck, revisão por IA.
- **Computacional × inferencial:** sensores determinísticos são baratos e rodam a cada mudança.
  Sensores por LLM (revisor, LLM-as-judge) são caros e ficam para o fim.
- **As mensagens dos sensores devem ser escritas para o LLM**, com a instrução de como corrigir.
- **Restringir a topologia** (uma stack, um padrão de camadas) diminui o que o harness precisa cobrir.
  Na prática: escolha um backend e apague o outro.
- **Limites:** testes gerados por IA ainda não são confiáveis, e erro de *intenção* (entender o
  requisito errado) nenhum sensor pega. É aí que você entra.

### 2.2 "Um mapa, não um manual de 1.000 páginas" (OpenAI, *Harness engineering*)

- `AGENTS.md` de cerca de 100 linhas funcionando como **índice**, que aponta para `docs/`
  (arquitetura, planos, specs de produto, qualidade).
- **Planos como artefatos versionados** (exec-plans com progresso e log de decisões).
- Camadas fixas, impostas por **linters e testes estruturais** cujas mensagens de erro trazem o remédio.
- O agente precisa **enxergar o app rodando**: DevTools/browser, logs consultáveis.
- O que não está no repositório não existe para o agente.

### 2.3 Harness para agentes de longa duração (Anthropic)

*Effective harnesses for long-running agents:*
- `init.sh` que sobe o ambiente, para o agente não perder tempo descobrindo como rodar o app.
- `feature_list.json` com um item por feature E2E e `passes: false`. O agente só pode virar o
  campo `passes`. JSON porque o modelo tende a não reescrever o arquivo.
- Arquivo de progresso + commits por feature. **Uma feature por vez**, nunca tentar fazer o app de uma só vez.
- Falha observada: o agente marcava como pronto depois de teste unitário ou `curl`. Melhorou muito
  quando foi instruído a testar **como um usuário, pelo navegador** (Puppeteer/Playwright).

*Harness design for long-running apps:*
- Papéis **planner → generator → evaluator**. O planner transforma um prompt de 1–4 frases em spec.
  O evaluator usa Playwright para clicar no app real.
- Agentes **elogiam o próprio trabalho**. Um avaliador separado e cético pega features "stubadas".
- "Contrato de sprint": definir "pronto" e os comportamentos testáveis **antes** de codar.
- Números: rodada solo de 20 min (US$ 9) entregou uma feature central quebrada; o harness completo levou horas.
  Para 50 min é preciso uma versão enxuta: 1 passada de planejamento, fatias pequenas, 1 avaliação no fim.

### 2.4 Boas práticas oficiais do Claude Code

- `CLAUDE.md` curto (< 200 linhas) com **os comandos exatos** (testar tudo, testar um arquivo,
  typecheck, lint) e as pegadinhas. Só o que o código não mostra.
- **Hooks para regras sem exceção** (o `CLAUDE.md` é só um conselho):
  - `PostToolUse` → formatter depois de cada edição.
  - `Stop` → roda `make check`; se falhar, `exit 2` devolve o erro ao agente e ele continua corrigindo.
- `permissions.deny` para `.env`, `git push` e comandos destrutivos.
- Skills (`.claude/skills/<nome>/SKILL.md`) para receitas repetíveis.
- Subagente revisor com ferramentas só de leitura (`Read, Grep, Glob`), pedindo bugs de corretude e não de estilo.
- Fluxo spec → sessão limpa para construir. Depois de 2 correções falhas, `/clear` e reescreva o prompt.

---

## 3. O que se sabe da entrevista da Brex

> ⚠️ As fontes são relatos anônimos e sites de preparação, não material oficial da Brex.

- **Provável tipo de problema: fintech.** Um prompt listado no PracHub como Brex pede um app
  full-stack de **contas, transações de crédito/débito e saldo**, com UI simples, testes e README.
  Variações plausíveis: aprovação de despesas, cartões com limite, reembolsos, orçamento por time.
- **O que separa uma resposta forte** (rubrica do PracHub):
  - dinheiro em **centavos inteiros** ou `Decimal`, nunca float;
  - checagem de saldo **atômica dentro da escrita**, não ler-e-depois-escrever;
  - status HTTP consistentes;
  - testes de saque a descoberto, valores malformados e conta inexistente;
  - **cortes de escopo declarados**.
- **Follow-ups prováveis:** condição de corrida entre processos, **idempotência** contra cobrança
  dupla, estorno sem mutar o histórico (ledger append-only).
- **Motivo de reprovação relatado:** um candidato atribuiu a reprovação a ter gastado tempo demais
  **configurando subagentes** em vez de se comprometer com um design e codar.
  → Toda a configuração do harness acontece **antes** da entrevista.
- **Dica de um funcionário (Blind):** deixe o agente fazer o trabalho braçal e narre o raciocínio
  de alto nível. Outro comentário: fatias pequenas, ler cada diff, testes rodando cedo.
- **Antipadrões que a Canva descreve:** "AI Showcase" (exibir a ferramenta), "Feature Marathon"
  (amplitude sem qualidade) e "Hands-Off" (deixar a IA decidir). O entrevistador pergunta "o que
  esse código faz?", então você precisa conseguir explicar cada trecho.
- **Outras dicas recorrentes:** rodar o código depois de cada mudança relevante; dar sua opinião
  antes de perguntar à IA; nunca ficar em silêncio enquanto o agente trabalha; fechar com
  2 minutos de resumo (o que foi feito, trade-offs, próximos passos).

---

## 4. Proposta de harness para 50 minutos

### 4.1 Princípios

1. **Tudo que não é decisão de produto fica pronto antes.** Na entrevista você só escreve a spec,
   aprova o plano, dirige e revisa.
2. **Feedback rápido > feedback completo.** `make check` precisa rodar em menos de ~30 s, porque o
   hook `Stop` vai chamá-lo o tempo todo. Isso pesa a favor do FastAPI em vez de Gradle/Spring.
3. **Uma stack só.** Apague o backend que não vai usar, para o agente não se confundir.
4. **Fatias verticais** (DB → API → UI → teste) em vez de "todo o backend, depois todo o front".
5. **Portável:** `AGENTS.md` como fonte e `CLAUDE.md` importando-o, assim o mesmo harness funciona no Cursor.

### 4.2 Estrutura proposta

```
AGENTS.md                  # ~80 linhas: mapa, comandos, camadas, definição de pronto
CLAUDE.md                  # @AGENTS.md + especificidades do Claude Code
Makefile                   # make dev | check | test | e2e | reset-db | seed
docs/
  SPEC.template.md         # problema, persona, jornada, MUST/SHOULD/WON'T, contrato de API
  features.json            # fatias com "passes": false (preenchido na hora)
  PROGRESS.md              # log curto de decisões e trade-offs (vira roteiro da demo)
  ARCHITECTURE.md          # camadas e onde cada coisa mora
  CONVENTIONS.md           # dinheiro, erros, validação, paginação, idempotência, auditoria
backend-python/
  tests/                   # conftest com DB em memória, TestClient, factories, teste de exemplo
  src/app/...              # fatia "messages" como exemplo canônico de ponta a ponta
frontend/
  src/components/ui/       # Button, Card, Table, EmptyState, ErrorState, Skeleton, Toast
  e2e/smoke.spec.ts        # Playwright: abre a home e verifica que os dados aparecem
.claude/
  settings.json            # permissions (allow make/poetry/npm; deny .env, push, rm -rf) + hooks
  hooks/                   # format-on-edit.sh, check-on-stop.sh (exit 2 com o erro para o LLM)
  skills/
    vertical-slice/        # receita: model → migration → schema → repo → service → REST/GQL → UI → teste
    verify-ui/             # sobe o app e roda o Playwright ou navega com o browser MCP
  agents/
    reviewer.md            # só leitura; corretude, segurança, dinheiro, concorrência
    qa.md                  # testa a jornada do usuário como um humano, via browser
  commands/
    spec.md                # /spec → entrevista você e gera docs/SPEC.md + features.json
    slice.md               # /slice N → implementa a fatia N seguindo a skill, roda check, faz commit
    wrap.md                # /wrap → reviewer + qa + atualiza README e PROGRESS
```

### 4.3 Roteiro dos 50 minutos (para ensaiar)

| Tempo | Você | Agente |
|---|---|---|
| 0–6 | Esclarece requisitos com o entrevistador, desenha a jornada do usuário, decide os cortes de escopo em voz alta | `/spec` gera `SPEC.md` + `features.json` a partir do que você dita |
| 6–9 | Revisa e aprova o plano (plan mode); explica a ordem das fatias | — |
| 9–38 | Narra decisões e trade-offs, lê cada diff, corrige o rumo, faz commit por fatia | `/slice 1..N`: implementa, o hook roda `make check`, ele corrige até ficar verde |
| 38–45 | Pede edge cases (overdraft, idempotência, validação) e discute concorrência | `reviewer` + `qa` em paralelo; aplica as correções |
| 45–50 | Demo da jornada, resumo de trade-offs e próximos passos | `README` atualizado |

**Não fazer na entrevista:** configurar subagentes ou hooks, tentar fazer o app de uma vez,
ficar em silêncio, aceitar código sem ler.

### 4.4 Preparação antes do dia

1. Construir o harness acima e validar que `make dev` e `make check` funcionam de um clone limpo.
2. Fazer **3 ensaios cronometrados** com prompts prováveis: transações/saldo, aprovação de
   despesas, cartões com limite. Medir o tempo até a 1ª fatia verde.
3. Depois de cada ensaio, **melhorar o harness** onde o agente errou (é o loop que a OpenAI e a
   Böckeler descrevem) e anotar em `PROGRESS.md`.
4. Ensaiar a fala dos 5 minutos iniciais apresentando o harness.

---

## Fontes

- [Harness engineering for coding agent users — Birgitta Böckeler, martinfowler.com](https://martinfowler.com/articles/harness-engineering.html)
- [Harness engineering: leveraging Codex in an agent-first world — OpenAI](https://openai.com/index/harness-engineering/)
- [Effective harnesses for long-running agents — Anthropic](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- [Harness design for long-running apps — Anthropic](https://www.anthropic.com/engineering/harness-design-long-running-apps)
- [Claude Code best practices — docs oficiais](https://code.claude.com/docs/en/best-practices)
- [How's the AI coding interview at Brex — Blind](https://www.teamblind.com/post/hows-the-ai-coding-interview-at-brex-0gsp4pq0)
- [Build AI-Assisted Full-Stack Transactions App — PracHub](https://prachub.com/interview-questions/build-ai-assisted-full-stack-transactions-app)
- [Brex Engineering Jobs: the AI-Assisted Loop — Standout](https://standout.work/blog/brex-engineering-jobs-apply)
- [AI-Assisted Coding Interview (2026) — Thita.ai](https://thita.ai/blog/interview/ai-assisted-coding-interview-guide)
- [AI interview success — Canva Engineering](https://www.canva.dev/blog/engineering/ai-interview-success/)
- [AI coding interviews — Hello Interview](https://www.hellointerview.com/learn/ai-coding/overview/introduction)
- [The agent-native repo: why AGENTS.md is the new standard — Harness](https://www.harness.io/blog/the-agent-native-repo-why-agents-md-is-the-new-standard)
- [AI repo harness guide — Adobe](https://opensource.adobe.com/ai-repo-harness-guide/04-Harness-Components/)
