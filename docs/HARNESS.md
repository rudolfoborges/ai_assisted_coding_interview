# Guia do harness

Este documento lista tudo o que o agente de código usa para trabalhar sozinho neste repositório:
skills, hooks, permissões, sensores (testes que guiam o agente) e documentos.
Para cada peça: **onde está**, **para que serve** e **quem a aciona**.

O processo de trabalho vem pronto das skills públicas do [Matt Pocock](https://github.com/mattpocock/skills),
copiadas sem alteração. O que é deste repositório são os **sensores em volta do processo**: hooks, `make check`,
testes de arquitetura e Playwright. Assim cada escolha tem uma referência externa para justificar.

## Visão geral

```
/grill-with-docs → /to-spec → /to-tickets → /clear → /implement <ticket> → (repete por ticket) → demo
   perguntas        spec.md     issues/01..NN          /tdd (red → green)
   GLOSSARY.md                  com bloqueios          make check (hook)
   docs/adr/                                           commit + /code-review
   └──────── mesma janela de contexto ────────┘

Quando quebra: /diagnosing-bugs        Depois de um ensaio: /retro
Em todos os passos: hooks (formatar, quality gate, estado da sessão) + make check / make e2e
```

O harness segue duas ideias da pesquisa:
- **Guias** orientam o agente *antes* de ele agir: `AGENTS.md`, skills, convenções e a fatia de referência.
- **Sensores** checam *depois* que ele age e devolvem o erro para ele corrigir: hooks, `make check`,
  testes de arquitetura e Playwright.

## Mapa rápido

| Peça | Onde | Para que serve | Quem aciona |
|---|---|---|---|
| Mapa do agente | `AGENTS.md`, `CLAUDE.md` | Comandos, regras, definição de pronto, fluxo de skills | Lido automaticamente pelo agente |
| Configuração das skills | `docs/agents/` | Onde ficam spec e tickets; como ler glossário e ADRs | Lido pelas skills |
| `/grill-with-docs` | `.claude/skills/grill-with-docs/` | Sabatina sobre o problema + glossário e ADRs | Você |
| `/to-spec` | `.claude/skills/to-spec/` | Transforma a conversa em `.scratch/<feature>/spec.md` | Você |
| `/to-tickets` | `.claude/skills/to-tickets/` | Quebra a spec em tickets verticais com bloqueios | Você |
| `/implement` | `.claude/skills/implement/` | Implementa um ticket com TDD, commita e revisa | Você |
| `/tdd` | `.claude/skills/tdd/` | Ciclo red → green nas fronteiras combinadas | `/implement` ou agente |
| `/code-review` | `.claude/skills/code-review/` | Review em 2 eixos (Standards e Spec) | `/implement`, agente ou você |
| `/diagnosing-bugs` | `.claude/skills/diagnosing-bugs/` | Bug difícil: reproduzir antes de corrigir | Agente ou você |
| `/retro` | `.claude/skills/retro/` | Sugere melhorias no harness depois de uma sessão | Você |
| Estado da sessão | `.claude/hooks/session-context.sh` | Tickets com status, próximo ticket, commits e servidores | Hook `SessionStart` |
| Formatar ao editar | `.claude/hooks/format-on-edit.sh` | Formata cada arquivo editado | Hook `PostToolUse` |
| Quality gate | `.claude/hooks/check-on-stop.sh` | Roda `make check` e devolve as falhas ao agente | Hook `Stop` |
| Permissões e hooks | `.claude/settings.json` | O que o agente pode rodar sem perguntar, o que é bloqueado | Claude Code |
| Comandos de build | `Makefile` | `dev`, `check`, `e2e`, `codegen`, `fmt`... | Você, o agente e os hooks |

---

## 1. Instruções para o agente

| Arquivo | Conteúdo |
|---|---|
| `AGENTS.md` | O **mapa**: stack, tabela "preciso de X → leia Y", comandos do `make`, fluxo por ticket, definição de pronto, regras obrigatórias (regras só em `services/`, erros de domínio, UTC, hooks gerados) e pegadinhas. É curto de propósito, para não lotar o contexto. Funciona também no Cursor e no Codex, que leem `AGENTS.md`. |
| `CLAUDE.md` | Importa o `AGENTS.md` (`@AGENTS.md`) e acrescenta o que é do Claude Code: como os hooks se comportam, a ordem das skills e o bloco `## Agent skills` que as skills do mattpocock procuram. |
| `docs/agents/issue-tracker.md` | O "issue tracker" é local: spec em `.scratch/<feature>/spec.md`, um arquivo por ticket em `.scratch/<feature>/issues/NN-*.md`, com uma linha `**Status:**` (`ready-for-agent` → `done`). |
| `docs/agents/domain.md` | Como as skills leem `GLOSSARY.md` e `docs/adr/`: usar os termos do glossário e avisar quando algo contradiz um ADR. |

Os dois arquivos de `docs/agents/` são o que a skill `setup-matt-pocock-skills` gera. Ela já foi aplicada
(tracker local, um contexto só); rode `/setup-matt-pocock-skills` de novo só para trocar de tracker.

## 2. O fluxo de skills

Todas vêm de [mattpocock/skills](https://github.com/mattpocock/skills), commit `1fffdf0`, licença MIT,
**sem alteração**. A origem e a licença estão em `.claude/skills/THIRD_PARTY_NOTICES.md`. Para atualizar,
copie de novo em vez de editar; ajustes deste repositório ficam em `docs/agents/`, `CLAUDE.md` e `PLAYBOOK.md`.

As marcadas "só manual" têm `disable-model-invocation: true`: só rodam quando você digita o nome.
As outras o agente também pode usar sozinho quando a descrição combina com a tarefa.

### Planejar (na mesma janela de contexto)

| Skill | Invocação | O que faz | Onde para e espera você |
|---|---|---|---|
| `/grill-with-docs <problema>` | Só manual | Chama `grilling` e `domain-modeling`. Pergunta em rodadas, cada pergunta com uma resposta recomendada ("yes" aceita). Fatos ele descobre sozinho no código. Grava termos em `GLOSSARY.md` e decisões difíceis de reverter em `docs/adr/`. | A cada rodada |
| `grilling` | Agente ou manual | O método da sabatina: árvore de decisões, pergunta só o que já dá para perguntar. | — |
| `domain-modeling` | Agente ou manual | Questiona termos vagos e testa cenários de borda. Cria ADR só quando a decisão é difícil de reverter, surpreendente e fruto de um trade-off real. Formatos em `GLOSSARY-FORMAT.md` e `ADR-FORMAT.md`. | — |
| `/to-spec` | Só manual | Sintetiza a conversa, sem perguntas novas: problema, solução, histórias de usuário, decisões de implementação e de teste, fora de escopo. Publica em `.scratch/<feature>/spec.md`. | Confirmar as fronteiras de teste (seams) |
| `/to-tickets` | Só manual | Quebra a spec em tickets "tracer bullet": cada um atravessa todas as camadas, é demonstrável sozinho e declara quais tickets o bloqueiam. Um arquivo por ticket em `.scratch/<feature>/issues/`. | Aprovar granularidade e bloqueios |

### Construir (um ticket por janela de contexto)

| Skill | Invocação | O que faz | Onde para e espera você |
|---|---|---|---|
| `/implement <ticket>` | Só manual | Lê o ticket e a spec, implementa com `/tdd`, roda os testes, commita e chama `/code-review`; commita as correções. | O que `/tdd` e `/code-review` perguntam |
| `tdd` | Agente ou manual | Um teste falhando → o mínimo para passar → repete. Testa só pelas interfaces públicas, nas fronteiras combinadas. Anti-padrões em `tests.md` e `mocking.md`. | Confirmar as fronteiras antes do primeiro teste |
| `codebase-design` | Agente ou manual | Vocabulário de módulos "profundos" (interface pequena, muito comportamento atrás). O `tdd` consulta quando a forma da interface está em dúvida. | — |
| `code-review` | Agente ou manual | Dois subagentes em paralelo. **Standards:** o diff segue `AGENTS.md`, `docs/CONVENTIONS.md` e `docs/ARCHITECTURE.md`? Mais uma lista de code smells do Fowler. **Spec:** faz o que o ticket pediu, sem faltar nem sobrar? | O ponto fixo do diff (`HEAD~1` para um ticket) |

### Quando precisar

| Skill | Invocação | O que faz |
|---|---|---|
| `diagnosing-bugs` | Agente ou manual | Primeiro monta um comando que reproduz o bug e fica vermelho; depois reduz o caso, levanta 3 a 5 hipóteses, instrumenta, corrige com teste de regressão e limpa os logs. |
| `/retro` | Só manual | Depois de um ensaio, lê a sessão e sugere melhorias no harness por gravidade: navegação, checks automáticos, padrões de código, `AGENTS.md` enxuto, ferramentas. Usa `writing-for-agents`. |
| `writing-for-agents` | Agente ou manual | Guia de como escrever `AGENTS.md`, `CLAUDE.md` e skills: ponteiros curtos, sem duplicação, sem instruções que não mudam o comportamento. |
| `/setup-matt-pocock-skills` | Só manual | Gera `docs/agents/` e o bloco `## Agent skills`. Já aplicado. |

### Higiene de contexto

Seguindo o próprio repositório do Matt Pocock: grill, spec e tickets na **mesma** janela, porque a spec
precisa do raciocínio da conversa, não de um resumo dele. Depois, `/clear` antes de cada `/implement`: o
ticket e a spec bastam, e o hook de início de sessão mostra qual é o próximo ticket.

## 3. Subagentes

Não há subagentes próprios. O `/code-review` cria os dele (um por eixo) a cada execução.

## 4. Hooks

Os scripts ficam em `.claude/hooks/` e são registrados em `.claude/settings.json`. O Claude Code lê os hooks
**quando a sessão começa**: depois de alterar um hook, abra uma sessão nova.

### `SessionStart` → `session-context.sh`
- **Quando:** ao iniciar, retomar, limpar (`/clear`) ou compactar a sessão.
- **O que faz:** imprime no contexto do agente, em ~15 linhas:
  - a spec e os tickets de `.scratch/*/issues/`, com `[x]` para `**Status:** done` e `[ ]` para o resto;
  - o próximo ticket, já como comando (`Next ticket: /implement .scratch/.../02-....md`);
  - os últimos 5 commits, quantos arquivos não foram commitados e se o backend e o frontend estão no ar.

  Sem spec, lembra o fluxo (`/grill-with-docs` → `/to-spec` → `/to-tickets` → `/implement`). É o que torna
  o `/clear` entre tickets seguro: a janela nova sabe onde a sessão parou.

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

## 5. Permissões (`.claude/settings.json`)

| Lista | Regras | Motivo |
|---|---|---|
| `allow` (sem perguntar) | `make`, `git status/diff/log/show/add/commit`, `.venv/bin/pytest`, `ruff`, `mypy`, `npm run`, `npx playwright/eslint/tsc/prettier`, `curl -s http://localhost:8080/*`, `jq` | O agente roda o ciclo de verificação e commita sem interromper você na entrevista |
| `deny` (bloqueado) | Ler/editar `.env`; editar `frontend/src/generated/**` (use `make codegen`); `git push`; `git reset --hard`; `rm -rf` | Segredos, arquivos gerados e ações destrutivas. A regra `Edit(backend-kotlin/**)` sobrou da remoção do Kotlin e não tem mais efeito. |

Configurações pessoais vão em `.claude/settings.local.json`, que o git ignora.

## 6. Makefile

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

## 7. Sensores no código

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

## 8. Documentação

| Arquivo | Para quem | Para que serve |
|---|---|---|
| `docs/HARNESS.md` | Você | Este guia |
| `docs/PLAYBOOK.md` | Você | Roteiro dos 50 min: checklist da véspera, preparação, fala de abertura apresentando o harness, roteiro passo a passo (comando, perguntas do agente e respostas prontas em cada passo), frases para narrar, recuperação de problemas, fechamento e prompts para ensaiar |
| `docs/ARCHITECTURE.md` | Agente e você | Desenho do sistema, regras de camada, arquivos da fatia de referência `messages`, organização do frontend e tabela de decisões de MVP × produção |
| `docs/CONVENTIONS.md` | Agente e `/code-review` | Padrões de API, envelope de erro e tabela de códigos, validação, tempo, testes e frontend (estados, formulários, textos, badges). É um dos "padrões do repo" do eixo Standards |
| `docs/agents/issue-tracker.md`, `docs/agents/domain.md` | Skills | Configuração do fluxo de skills (seção 1) |

Criados durante o uso (ainda não existem), todos commitados com o código:

| Arquivo | Quem cria | Conteúdo |
|---|---|---|
| `.scratch/<feature>/spec.md` | `/to-spec` | A spec do produto da entrevista |
| `.scratch/<feature>/issues/NN-*.md` | `/to-tickets` | Um ticket por arquivo: o que construir, bloqueios, status e critérios de aceite |
| `GLOSSARY.md` (raiz) | `domain-modeling`, via `/grill-with-docs` | Vocabulário do domínio. Só termos, sem detalhes de implementação |
| `docs/adr/NNNN-*.md` | `domain-modeling` | Decisões difíceis de reverter, com o porquê |

Na raiz, o `README.md` traz o quick start e a tabela de arquivos do harness.

## 9. Código de referência

O agente copia a fatia `messages`. A lista completa de arquivos, do model ao e2e, está em
`docs/ARCHITECTURE.md`. Peças reaproveitáveis:

- **Backend:**
  - `app/core/errors.py`: erros de domínio, envelope de erro, `parse_input` para GraphQL.
  - `app/core/config.py`: configuração por variável de ambiente.
  - `app/models/base.py`: `UTCDateTime`, `TimestampMixin`.
  - `app/schemas/common.py`: `Page[T]`.
- **Frontend:**
  - `src/components/ui/`: AppShell, Card, Button, InputField, SelectField, Badge, Alert, EmptyState, ErrorState, Skeleton.
  - `src/lib/format.ts`: datas (`formatDateTime`, `formatRelative`).
  - `src/lib/errors.ts`: mensagem e código de erro do Apollo.

## 10. Arquivos de execução (ignorados pelo git)

| Caminho | O que é |
|---|---|
| `.claude/.state/` | Hashes do último verde e contador de falhas do quality gate |
| `backend-python/app.db`, `e2e.db` | SQLite de desenvolvimento e do e2e |
| `backend-python/.venv/`, `frontend/node_modules/` | Dependências |
| `frontend/test-results/`, `playwright-report/` | Traces, screenshots e `error-context.md` de falhas do Playwright |

## 11. Como evoluir o harness

- **O agente repetiu um erro:** primeiro, uma linha em `AGENTS.md` (guia). Se for grave ou voltar a acontecer,
  transforme em sensor: um teste em `test_architecture.py` ou uma regra de lint, sempre com mensagem de correção.
- **Depois de cada ensaio:** rode `/retro` na mesma sessão. Erro mecânico vira check automático (lint, teste
  de arquitetura); questão de julgamento vira uma linha em `docs/CONVENTIONS.md`, que o `/code-review` lê.
- **Processo novo:** procure primeiro uma skill no repositório do mattpocock, em vez de escrever uma própria.
  Copie sem editar e registre em `THIRD_PARTY_NOTICES.md`.
- **Mantenha o `AGENTS.md` curto:** detalhes vão para `docs/`, carregados só quando necessários.
