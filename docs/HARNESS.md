# Guia do harness

Este documento lista tudo o que foi criado para o agente de código trabalhar sozinho neste repositório:
comandos, skills, subagentes, hooks, permissões, sensores (testes que guiam o agente) e documentos.
Para cada peça: **onde está**, **para que serve** e **quem a aciona**.

## Visão geral

```
/grill-with-docs  →  /spec  →  /slice (uma fatia por vez, repete)  →  /wrap  →  demo
   perguntas         SPEC.md      model → service → API → testes        review + QA
   GLOSSARY.md       features.json → codegen → UI → e2e → commit         notas da demo
   docs/adr/

Em todos os passos:  hooks (formatar, quality gate, estado da sessão)  +  make check / make e2e
```

O harness segue duas ideias da pesquisa:
- **Guias** orientam o agente *antes* de ele agir: `AGENTS.md`, skills, convenções e a fatia de referência.
- **Sensores** checam *depois* que ele age e devolvem o erro para ele corrigir: hooks, `make check`,
  testes de arquitetura e Playwright.

## Mapa rápido

| Peça | Onde | Para que serve | Quem aciona |
|---|---|---|---|
| Mapa do agente | `AGENTS.md`, `CLAUDE.md` | Comandos, regras, definição de pronto | Lido automaticamente pelo agente |
| `/grill-with-docs` | `.claude/skills/grill-with-docs/` | Sabatina sobre o problema + glossário e ADRs | Você (só manualmente) |
| `/spec` | `.claude/commands/spec.md` | Gera `docs/SPEC.md` e as fatias em `features.json` | Você |
| `/slice` | `.claude/commands/slice.md` | Implementa, testa e commita uma fatia | Você |
| `/wrap` | `.claude/commands/wrap.md` | Review + QA antes da demo e notas da apresentação | Você |
| `vertical-slice` | `.claude/skills/vertical-slice/` | Receita passo a passo de uma fatia completa | Agente (por contexto) ou `/vertical-slice` |
| `money-ledger` | `.claude/skills/money-ledger/` | Padrões para dinheiro: centavos, débito atômico, ledger, idempotência | Agente (por contexto) ou `/money-ledger` |
| `verify-ui` | `.claude/skills/verify-ui/` | Como verificar a UI como um usuário (Playwright) | Agente (por contexto) ou `/verify-ui` |
| `grilling` | `.claude/skills/grilling/` | A sabatina em rodadas, com resposta recomendada | `/grill-with-docs` ou agente |
| `domain-modeling` | `.claude/skills/domain-modeling/` | Escreve `GLOSSARY.md` e ADRs | `/grill-with-docs` ou agente |
| `reviewer` | `.claude/agents/reviewer.md` | Code review cético, só leitura | `/wrap` ou o agente principal |
| `qa` | `.claude/agents/qa.md` | Testa o produto como usuário e adversário | `/wrap` ou o agente principal |
| Estado da sessão | `.claude/hooks/session-context.sh` | Resumo das fatias, commits e servidores | Hook `SessionStart` |
| Formatar ao editar | `.claude/hooks/format-on-edit.sh` | Formata cada arquivo editado | Hook `PostToolUse` |
| Quality gate | `.claude/hooks/check-on-stop.sh` | Roda `make check` e devolve as falhas ao agente | Hook `Stop` |
| Permissões e hooks | `.claude/settings.json` | O que o agente pode rodar sem perguntar, o que é bloqueado | Claude Code |
| Comandos de build | `Makefile` | `dev`, `check`, `e2e`, `codegen`, `fmt`... | Você, o agente e os hooks |

---

## 1. Instruções para o agente

| Arquivo | Conteúdo |
|---|---|
| `AGENTS.md` | O **mapa**: stack, tabela "preciso de X → leia Y", comandos do `make`, fluxo de trabalho por fatia, definição de pronto, regras obrigatórias (dinheiro em centavos, regras só em `services/`, erros de domínio, UTC, hooks gerados) e pegadinhas. É curto de propósito, para não lotar o contexto. Funciona também no Cursor e no Codex, que leem `AGENTS.md`. |
| `CLAUDE.md` | Importa o `AGENTS.md` (`@AGENTS.md`) e acrescenta o que é do Claude Code: como os hooks se comportam, quais comandos, skills e subagentes existem, e quando usar subagentes em paralelo. |

## 2. Comandos (slash commands)

Ficam em `.claude/commands/`. Você digita `/<nome> <argumentos>` no Claude Code.

### `/grill-with-docs <problema>`
- **Onde:** `.claude/skills/grill-with-docs/SKILL.md` (é uma skill, mas só roda quando você chama).
- **Para que serve:** o agente te sabatina sobre o problema **em rodadas**. Cada pergunta vem numerada
  e com uma resposta recomendada; responder "yes" aceita a recomendação. Fatos que ele consegue descobrir
  sozinho (no código, no ambiente) ele não pergunta.
  Enquanto a conversa anda, grava os termos do domínio em `GLOSSARY.md` e as decisões difíceis de reverter em `docs/adr/`.
- **Como funciona:** o arquivo só delega para duas skills, `grilling` e `domain-modeling` (seção 3).
- **Na entrevista:** no máximo 2 rodadas, depois `/spec` na mesma conversa (ver `docs/PLAYBOOK.md`).

### `/spec <problema + decisões>`
- **Onde:** `.claude/commands/spec.md`
- **Para que serve:** planejar sem escrever código. Gera `docs/SPEC.md` a partir de `docs/SPEC.template.md`, com:
  - a jornada principal;
  - o escopo em MUST / SHOULD / WON'T;
  - o modelo de dados, a API e as regras com seus códigos de erro.

  Também reescreve `docs/features.json` com 3 a 6 fatias verticais, cada uma com critérios de aceite e `"passes": false`.
- Se o `/grill-with-docs` rodou antes, trata as respostas como decisões, usa os termos do `GLOSSARY.md` e respeita os ADRs.
- Termina com um resumo curto e **espera sua aprovação**.

### `/slice [id] [instruções]`
- **Onde:** `.claude/commands/slice.md`
- **Para que serve:** implementar uma fatia de ponta a ponta. Sem id, pega a menor fatia com `"passes": false`.
  1. Anuncia o plano em 2 ou 3 linhas.
  2. Constrói seguindo a skill `vertical-slice`, e a `money-ledger` se a fatia movimenta dinheiro.
  3. Roda `make check` e `make e2e`.
  4. Marca `"passes": true`, registra a decisão em `PROGRESS.md` e commita `feat(<id>): ...`.

### `/wrap [minutos restantes]`
- **Onde:** `.claude/commands/wrap.md`
- **Para que serve:** a passada antes da demo.
  1. Roda os subagentes `reviewer` e `qa` em paralelo.
  2. Corrige só o que é grave e cabe no tempo, com teste.
  3. Garante `make verify` verde.
  4. Atualiza o README e o `PROGRESS.md` (roteiro da demo, trade-offs, próximos passos de produção).
  5. Commita e imprime um resumo de 3 frases para você falar.

## 3. Skills

Ficam em `.claude/skills/<nome>/SKILL.md`. O agente carrega uma skill sozinho quando a descrição combina
com a tarefa, então o contexto só recebe o conteúdo quando ele é necessário. Você também pode chamar pelo nome (`/<nome>`).

### Skills deste harness

| Skill | Quando é usada | O que ensina |
|---|---|---|
| `vertical-slice` | Implementar uma fatia ou uma entidade, endpoint ou tela nova | Os 10 passos de uma fatia: enquadrar → model → schemas → service → testes → REST → GraphQL → codegen → UI → e2e → fechar (`features.json`, `PROGRESS.md`, commit). Aponta o arquivo da fatia `messages` para copiar em cada passo. |
| `money-ledger` | Qualquer coisa com valor: contas, saldos, transações, cartões, limites, reembolsos | Centavos inteiros; débito atômico com `UPDATE ... WHERE balance_cents >= :amount`; ledger append-only; chave de idempotência; `CheckConstraint`; a lista de testes de borda; frases para explicar as escolhas na entrevista. |
| `verify-ui` | Depois de qualquer mudança de UI, antes de marcar uma fatia como pronta | Escrever specs Playwright por jornada (seletores por papel, dados únicos), rodar e ler `error-context.md` quando falha, checar visualmente os estados e relatar o que foi ou não verificado. |

### Skills de terceiros (mattpocock/skills)

Copiadas **sem alteração** de [github.com/mattpocock/skills](https://github.com/mattpocock/skills) no commit
`1fffdf0`, licença MIT. A origem e a licença estão em `.claude/skills/THIRD_PARTY_NOTICES.md`.
Para atualizar, copie de novo em vez de editar. Ajustes para a entrevista ficam nos nossos arquivos (`/spec`, `PLAYBOOK.md`).

| Skill | Arquivos | Para que serve |
|---|---|---|
| `grill-with-docs` | `SKILL.md` | Ponto de entrada do `/grill-with-docs`. Só chama `grilling` e `domain-modeling`. Tem `disable-model-invocation: true`: o agente nunca a usa por conta própria. |
| `grilling` | `SKILL.md` | O método da sabatina: monta uma árvore de decisões, pergunta em rodadas só o que já dá para perguntar, sempre com recomendação, e espera a resposta. Fatos ele busca sozinho; as decisões são suas. |
| `domain-modeling` | `SKILL.md`, `GLOSSARY-FORMAT.md`, `ADR-FORMAT.md` | Constrói a linguagem do domínio: questiona termos vagos, testa cenários de borda, confere com o código, grava `GLOSSARY.md` na hora e só cria ADR quando a decisão é difícil de reverter, surpreendente e fruto de um trade-off real. Os dois arquivos de formato definem os modelos do glossário e do ADR. |

## 4. Subagentes

Ficam em `.claude/agents/`. Cada um roda com contexto próprio e devolve só o resultado.

| Subagente | Ferramentas | O que faz | O que devolve |
|---|---|---|---|
| `reviewer` | Read, Grep, Glob, Bash | Review cético do diff, **sem editar nada**. Procura, por prioridade: critério de aceite sem teste, erro de regra de negócio, integridade de dinheiro/dados, tratamento de erro, segurança, testes fracos, estados da UI. Ignora estilo. | Até 8 achados: severidade, arquivo:linha, cenário que falha, correção sugerida |
| `qa` | Read, Grep, Glob, Bash, Write, Edit | Testa o produto como usuário e adversário: roda `make e2e`, cria specs para jornadas sem teste, testa bordas da API (0, máximo, saldo exato, 1 centavo a mais, repetição, ids inexistentes). Só escreve em `frontend/e2e/` e `backend-python/tests/`; **não corrige código**. | Passando / Bugs (com passos e teste que falha) / Não coberto |

## 5. Hooks

Os scripts ficam em `.claude/hooks/` e são registrados em `.claude/settings.json`. O Claude Code lê os hooks
**quando a sessão começa**: depois de alterar um hook, abra uma sessão nova.

### `SessionStart` → `session-context.sh`
- **Quando:** ao iniciar, retomar, limpar (`/clear`) ou compactar a sessão.
- **O que faz:** imprime no contexto do agente, em ~15 linhas, o produto, a lista de fatias com `[x]`/`[ ]`,
  a próxima fatia, os últimos 5 commits, quantos arquivos não foram commitados e se o backend e o frontend estão no ar.
  Assim uma janela de contexto nova sabe onde a sessão parou.

### `PostToolUse` (Edit|Write) → `format-on-edit.sh`
- **Quando:** depois de cada arquivo criado ou editado pelo agente.
- **O que faz:**
  - `.py` do backend: `ruff format` mais ordenação de imports.
  - `.ts/.tsx/.js/.jsx/.css` do frontend: `prettier`, que também ordena as classes do Tailwind.
  - Ignora `frontend/src/generated/`.
- **Por que não faz lint completo:** o `ruff --fix` apagaria um import que o agente acabou de adicionar e só
  vai usar na edição seguinte. O lint completo fica para o `Stop`. Esse hook nunca bloqueia o agente.

### `Stop` → `check-on-stop.sh` (o quality gate)
- **Quando:** toda vez que o agente vai encerrar a resposta.
- **O que faz:** calcula um hash do conteúdo de cada app (`backend-python/`, `frontend/`) usando o git.
  Entram arquivos versionados e novos; ficam de fora os ignorados, como caches e build.
  Só roda o check de quem mudou desde o último verde (`make check-backend` e/ou `make check-frontend`).
  - **Passou:** o agente pode parar. O hash fica salvo em `.claude/.state/`.
  - **Falhou:** devolve ao agente as últimas 60 linhas do erro, com a instrução de corrigir a causa sem
    enfraquecer testes, e ele continua trabalhando.
  - **3 rodadas falhando:** libera o agente e mostra para você: "Quality gate ... still failing ... Over to you."
    Isso evita loop infinito.
- **Custo:** ~0,1 s quando nada mudou; ~3 s só backend; ~7 s os dois.
- **Desligar:** inicie o Claude Code com `HARNESS_SKIP_CHECK=1`, para explorar algo sem o gate.

## 6. Permissões (`.claude/settings.json`)

| Lista | Regras | Motivo |
|---|---|---|
| `allow` (sem perguntar) | `make`, `git status/diff/log/show/add/commit`, `.venv/bin/pytest`, `ruff`, `mypy`, `npm run`, `npx playwright/eslint/tsc/prettier`, `curl -s http://localhost:8080/*`, `jq` | O agente roda o ciclo de verificação e commita sem interromper você na entrevista |
| `deny` (bloqueado) | Ler/editar `.env`; editar `frontend/src/generated/**` (use `make codegen`); `git push`; `git reset --hard`; `rm -rf` | Segredos, arquivos gerados e ações destrutivas. A regra `Edit(backend-kotlin/**)` sobrou da remoção do Kotlin e não tem mais efeito. |

Configurações pessoais vão em `.claude/settings.local.json`, que o git ignora.

## 7. Makefile

Todos os comandos rodam na raiz. `make help` lista tudo.

| Alvo | O que faz |
|---|---|
| `make setup` | Instala o backend (`.venv` dentro de `backend-python/`) e o frontend (`node_modules`) |
| `make dev` | Sobe backend :8080 e frontend :3000 juntos (Ctrl+C derruba os dois) |
| `make dev-backend` / `make dev-frontend` | Sobe só um dos dois |
| `make check` | Gate rápido (~7 s): `check-backend` + `check-frontend` |
| `make check-backend` | `ruff format --check`, `ruff check`, `mypy`, `pytest` |
| `make check-frontend` | `prettier --check`, `eslint --max-warnings=0`, `tsc --noEmit` |
| `make test` | Testes do backend com relatório de cobertura |
| `make e2e` | Playwright; sobe os servidores se não estiverem no ar |
| `make verify` | `check` + `e2e`: a definição de pronto completa |
| `make codegen` | Exporta o schema GraphQL e regenera os hooks tipados do frontend |
| `make fmt` | Corrige formatação e lint seguro nos dois apps |
| `make reset-db` | Apaga os SQLite locais (são recriados e populados no próximo start) |
| `make clean` | Remove caches e artefatos de teste |

## 8. Sensores no código

Testes e configurações que pegam erros do agente e dizem como corrigir.

| Arquivo | O que vigia |
|---|---|
| `backend-python/tests/test_architecture.py` | Regras de camada via AST: services não importam FastAPI/Strawberry; a camada de API não faz SQL (`select`, `.query`, `.execute`, `.commit`...); models não importam camadas de cima; todo model está registrado em `models/__init__.py`. Cada falha traz a instrução de correção. |
| `backend-python/tests/test_graphql_schema_export.py` | Falha se `schema.graphql` estiver desatualizado em relação ao schema real, e manda rodar `make codegen`. |
| `backend-python/tests/test_messages_rest.py`, `test_messages_graphql.py` | Testes de referência da fatia `messages`: caminho feliz, validação, 404, paginação, códigos de erro no REST e no GraphQL. |
| `backend-python/tests/conftest.py` | Banco SQLite em memória recriado a cada teste; fixtures `client`, `db` e `graphql`. |
| `backend-python/tests/factories.py` | `make_<model>(db, **overrides)` para montar dados de teste. |
| `frontend/e2e/messages.spec.ts` | Jornada no navegador: postar uma mensagem e vê-la no topo; botão desabilitado com texto vazio. |
| `frontend/playwright.config.ts` | Sobe backend (com `e2e.db` descartável) e frontend se não estiverem no ar; guarda trace e screenshot em falhas. |
| `backend-python/scripts/export_schema.py` + `backend-python/schema.graphql` | Exporta o SDL que o codegen do frontend lê, sem servidor rodando. |
| `frontend/codegen.ts` | Gera `src/generated/graphql.ts` (hooks Apollo tipados) a partir do SDL. |
| `backend-python/pyproject.toml` | Regras do ruff (inclui bugbear e datetimes sem fuso), mypy com plugins do Pydantic e Strawberry, configuração do pytest e da cobertura. |
| `frontend/eslint.config.js`, `frontend/.prettierignore` | ESLint com regras tipadas; ignora código gerado e artefatos. |

## 9. Documentação (`docs/`)

| Arquivo | Para quem | Para que serve |
|---|---|---|
| `docs/HARNESS.md` | Você | Este guia |
| `docs/PLAYBOOK.md` | Você | Roteiro dos 50 min: checklist da véspera, fala de abertura apresentando o harness, linha do tempo com comandos, como usar o grill no tempo da entrevista, frases para narrar, recuperação de problemas, fechamento e prompts para ensaiar |
| `docs/ARCHITECTURE.md` | Agente e você | Desenho do sistema, regras de camada, arquivos da fatia de referência `messages`, organização do frontend e tabela de decisões de MVP × produção |
| `docs/CONVENTIONS.md` | Agente | Padrões de API, envelope de erro e tabela de códigos, validação, dinheiro, tempo, testes e frontend (estados, formulários, textos, badges) |
| `docs/SPEC.template.md` | Agente (`/spec`) | Modelo de spec de uma tela: problema, jornada, MUST/SHOULD/WON'T, modelo de dados, API, regras e bordas, fora de escopo |
| `docs/features.json` | Agente e hooks | Fatias verticais com critérios de aceite, testes e `passes`. Fonte do "próximo passo" do `/slice` e do hook de sessão |
| `docs/PROGRESS.md` | Agente e você | Log curto de decisões e trade-offs por fatia; vira o roteiro da demo |

Criados durante o uso (ainda não existem):

| Arquivo | Quem cria | Conteúdo |
|---|---|---|
| `docs/SPEC.md` | `/spec` | A spec do produto da entrevista |
| `GLOSSARY.md` (raiz) | `domain-modeling`, via `/grill-with-docs` | Vocabulário do domínio. Só termos, sem detalhes de implementação |
| `docs/adr/NNNN-*.md` | `domain-modeling` | Decisões difíceis de reverter, com o porquê |

Na raiz, o `README.md` traz o quick start e a tabela de arquivos do harness.

## 10. Código de referência

O agente copia a fatia `messages`. A lista completa de arquivos, do model ao e2e, está em
`docs/ARCHITECTURE.md`. Peças reaproveitáveis:

- **Backend:**
  - `app/core/errors.py`: erros de domínio, envelope de erro, `parse_input` para GraphQL.
  - `app/core/config.py`: configuração por variável de ambiente.
  - `app/models/base.py`: `UTCDateTime`, `TimestampMixin`.
  - `app/schemas/common.py`: `Page[T]`.
- **Frontend:**
  - `src/components/ui/`: AppShell, Card, Button, InputField, SelectField, Badge, Alert, EmptyState, ErrorState, Skeleton.
  - `src/lib/format.ts`: `formatMoney`, `parseMoneyToCents`, datas.
  - `src/lib/errors.ts`: mensagem e código de erro do Apollo.

## 11. Arquivos de execução (ignorados pelo git)

| Caminho | O que é |
|---|---|
| `.claude/.state/` | Hashes do último verde e contador de falhas do quality gate |
| `backend-python/app.db`, `e2e.db` | SQLite de desenvolvimento e do e2e |
| `backend-python/.venv/`, `frontend/node_modules/` | Dependências |
| `frontend/test-results/`, `playwright-report/` | Traces, screenshots e `error-context.md` de falhas do Playwright |

## 12. Como evoluir o harness

- **O agente repetiu um erro:** primeiro, uma linha em `AGENTS.md` (guia). Se for grave ou voltar a acontecer,
  transforme em sensor: um teste em `test_architecture.py` ou uma regra de lint, sempre com mensagem de correção.
- **Uma receita apareceu duas vezes:** vire uma skill em `.claude/skills/<nome>/SKILL.md`, com uma `description` que diga quando usar.
- **Depois de cada ensaio:** anote no `PROGRESS.md` onde o agente travou e ajuste o guia ou o sensor correspondente.
- **Mantenha o `AGENTS.md` curto:** detalhes vão para `docs/` e skills, carregados só quando necessários.
