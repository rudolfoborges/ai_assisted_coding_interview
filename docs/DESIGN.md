# Design: Avaliação técnica

Como a UI da feature `avaliacao-tecnica` se parece e se comporta. A spec diz **o que** a tela faz; este doc diz
**como** ela aparece: tons, componentes, layout, textos e mensagens de erro. Protótipos navegáveis no canvas
[Avaliação técnica: design system e protótipos](https://claude.ai/artifact/1ByL8q27DfwGrNHecLT3Bf).

A UI é em inglês (como o slice `messages`); os textos entre aspas abaixo são a cópia exata. Vocabulário: `GLOSSARY.md`.

## Princípios

- **Neutro por padrão.** Base zinc dos primitivos de `src/components/ui`. Cor só quando carrega significado,
  sempre pelo mapa de tons abaixo.
- **Estado visível.** Status do Convite e tempo restante aparecem em toda tela onde mudam o que a pessoa pode fazer.
- **Cor com texto.** Todo status leva texto e ícone além da cor; o significado sobrevive em escala de cinza.

## Fundamentos

- **Fontes:** `font-sans` e `font-mono` como estão no `@theme`. Os protótipos usam Inter e JetBrains Mono só como
  aproximação visual.
- **Tipografia:** título da página `text-2xl font-semibold`; título de Desafio `text-lg font-semibold`; título de card
  `text-base font-semibold`; corpo e campos `text-sm`; rótulo `text-sm font-medium text-zinc-700`; legenda
  `text-xs text-zinc-500`. Código, chamadas e valores de casos em `font-mono text-[13px]`; relógio e Notas com
  `tabular-nums`.
- **Raio:** `rounded-md` em controles, alertas e editor; `rounded-xl` em cards; `rounded-full` em badges.
- **Elevação:** só a do `Card` (`shadow-sm` + `ring-zinc-200`).
- **Foco:** contorno de 2 px zinc-900, deslocado 2 px (o do `Button`).
- **Layout da equipe:** `AppShell` (`max-w-5xl`), com a marca "Technical assessments" no lugar de "Playground".
- **Layout do Candidato:** largura total, sem `AppShell` (a página não tem área da equipe): cabeçalho com a marca e o
  título da Avaliação, duas colunas 5/12 (enunciado) e 7/12 (editor) que empilham abaixo de `lg`.

## Mapa de tons

Toda cor de status vem daqui. Os tons são os do `Badge` (`neutral`, `info`, `success`, `warning`, `danger`).

| Conceito | Valor | Tom | Ícone |
|---|---|---|---|
| Status do Convite | Pending | `neutral` | círculo |
| Status do Convite | Started | `info` | relógio |
| Status do Convite | Concluded | `success` | check |
| Caso de teste | Passed / Failed | `success` / `danger` | check / x |
| Tempo restante | > 5 min / ≤ 5 min / ≤ 1 min | `neutral` / `warning` / `danger` | relógio |
| Entrega | "Submission received" | `success` | check na aba |
| Dificuldade | Easy / Medium / Hard | sem tom | 1, 2 ou 3 barras preenchidas |

## Componentes

Os existentes estão em `src/components/ui` e mantêm a API. Os novos entram no mesmo diretório e reusam os tons do `Badge`.

- **StatusBadge** `status="pending|started|concluded"`: envolve `Badge` e escolhe tom, ícone e texto pelo mapa.
- **DifficultyTag** `difficulty`: três barras cinza (preenchidas conforme o nível) + "Easy", "Medium" ou "Hard".
- **StatTile**: rótulo com ícone do status + número grande. Três lado a lado no detalhe da Avaliação.
- **ChallengeOption**: `label` com checkbox visualmente oculto, círculo com o número da ordem de seleção (vazio quando
  não selecionado), título e `DifficultyTag`. Selecionado: anel de 2 px zinc-900. Desmarcar renumera os seguintes.
  Botão "Preview" / "Hide" ao lado abre o enunciado e a assinatura da função.
- **CopyLinkButton**: `Button` secundário `sm` "Copy link"; depois de copiar mostra "Copied" em `success` por 2 s.
  `aria-label` com o nome do Candidato.
- **Countdown**: calculado do fim previsto que vem do servidor, nunca de um relógio local. `role="timer"`, tom pelo
  mapa, anúncio por `aria-live` só em 5 min e 1 min. Em 00:00 recarrega o status do Convite.
- **Tabs**: `role="tablist"`, ordem da Avaliação ("1 Two Sum"), setas ← → trocam de aba. A aba com Entrega mostra um
  check `success` com `aria-label="Submitted"`.
- **CodeEditor**: `<textarea>` monoespaçado, fundo `zinc-950`, texto `zinc-100`, `spellcheck={false}`. Barra superior com
  o `label` "solution.py" (+ "Code for <Desafio>" só para leitor de tela) e o contador "N / 20,000"
  (`CODE_MAX_LENGTH`). Tab insere 4 espaços; Esc libera o foco para a próxima tecla Tab. Acima do limite o contador
  fica vermelho, aparece "Your code is longer than 20,000 characters. Shorten it to run or submit." e Run e Submit
  ficam desabilitados.
- **TestCaseRow**: `Badge` "Passed"/"Failed", a chamada (`two_sum([3, 2, 4], 6)`), "Expected" e "Got". O obtido errado
  em vermelho e negrito; exceção mostra a mensagem do erro no lugar do obtido. Serve aos casos visíveis (Candidato) e
  aos ocultos (equipe).
- **ScoreCell**: Nota com uma casa decimal, `tabular-nums`, alinhada à direita. Nota nula vira "—" com
  `aria-label="No score yet"`. Desafio sem Entrega num Convite Concluído: "0.0" com "No submission" embaixo.
- **CodeBlock**: `<pre>` só leitura, mesmo visual do editor. Sem Entrega: caixa tracejada com "No submission" e
  "It counts as 0 in the score.", para não confundir com uma Entrega que tirou 0.

## Telas

### Área da equipe (`/`): tickets 01 e 02

- `AppShell` "Assessments" / "Build an assessment from the catalog, invite candidates and compare their scores."
- Grade `1fr / 1.4fr` (como `MessagesPage`): card "New assessment" e card "Your assessments" ("Newest first").
- **New assessment** ("Same challenges and duration for every candidate."): "Title"; "Duration (minutes)" com hint
  "15 to 180 minutes, counted from when the candidate clicks Start." e erro "Must be between 15 and 180.";
  `fieldset` "Challenges · in the order you select them" com um `ChallengeOption` por Desafio do Catálogo; rodapé
  "Assessments can't be edited after they are created." e botão "Create assessment". Sucesso: `Alert` "Assessment
  created" / "Open it in the list to invite candidates."
- **Your assessments**: tabela com Assessment (título com link + "Created <data>"), Duration, Challenges e Invitations
  (três contadores ícone + número, `aria-label="2 pending"`), com legenda dos ícones embaixo.

### Detalhe da Avaliação (`/assessments/[id]`): tickets 02 e 06

- Link "← Assessments", título, linha "60 min · 3 challenges · Created <data>".
- Três `StatTile` (Pending, Started, Concluded).
- Card "Invite candidate" ("Creates a unique link. Send it through the channel you already use."): "Name", "Email",
  botão "Invite". Sucesso: `Alert` "Invitation created" / "Copy the link from the candidates list." e campos limpos.
- Card "Challenges" ("In the order candidates see them."): lista numerada com `DifficultyTag`.
- Card "Candidates" ("Concluded first, highest score on top. Scores appear only once an invitation is concluded."):
  tabela Candidate (nome + e-mail), Status (`StatusBadge`), Score, uma coluna por Desafio ("1 · Two Sum") com
  `ScoreCell`, e as ações "View" (só Concluído, abre o detalhe do Convite) e `CopyLinkButton`.

### Detalhe do Convite (`/invitations/[id]`): ticket 06

- Link "← <título da Avaliação>", nome do Candidato + `StatusBadge`, linha "<e-mail> · Started <hora> · Concluded
  <hora>" (acrescente ", when time ran out" quando o fim veio da Duração). À direita, "Score" com a Nota grande.
- Um card-resumo por Desafio (nota, "3 of 4 hidden passed", barra), com âncora para a seção dele.
- Uma seção por Desafio, na ordem da Avaliação: título + `DifficultyTag`, "Submitted <hora> · 3 of 4 passed" e nota;
  corpo com "Submitted code" (`CodeBlock`) ao lado de "Hidden test cases" (`TestCaseRow`). Sem Entrega: o `CodeBlock`
  tracejado, sem a lista de casos.
- Convite ainda não Concluído: `Alert` info "Results aren't available yet" / "Scores and submissions show up once the
  invitation is concluded, by the candidate or when time runs out at <hora>."

### Página do Candidato (`/take/[token]`): tickets 03, 04 e 05

- **Pendente**: card central "You're invited to a technical assessment", título, três fatos (Challenges, Duration,
  Language: Python), "Before you start" com cinco itens (o relógio começa no Start e não pausa; Run quantas vezes
  quiser e não é salvo; reenviar vale a última Entrega; Entregas também passam por casos ocultos iguais para todos;
  ao fim do tempo vale o que foi enviado), rodapé "Make sure you have <N> uninterrupted minutes." e botão "Start".
- **Iniciado**: cabeçalho com título, `Countdown` e "Finish assessment"; `Tabs` dos Desafios; à esquerda o enunciado
  ("<N> · <título>", `DifficultyTag`, texto, "Function" com a assinatura, "Visible test cases" com "Case N", a chamada e
  "Returns <valor>"); à direita o `CodeEditor`, com "Not submitted yet" ou "Last submitted at <hora>. Resubmit to
  replace it." na barra inferior, ao lado de "Run" (secundário) e "Submit" (primário).
- **Run results** abaixo do editor: "Not run yet" e "Click Run to check your code against the visible test cases.
  Runs aren't saved." antes da primeira Execução; depois "<x> of <y> visible cases passed" e um `TestCaseRow` por caso.
  Erro de sintaxe ou função ausente: a mensagem uma vez no topo, em bloco mono `danger`, e um `Badge` "Case N failed"
  por caso.
- **Submit**: `Alert` "Submission received" / "<Desafio> at <hora>. You can resubmit while time remains; the last
  submission counts." e check na aba. Nenhuma Nota nem caso oculto.
- **Finish assessment**: o botão vira uma confirmação na mesma linha, "Finish now? You can't submit after this." com
  "Cancel" e "Finish" (decisão de design: concluir é irreversível).
- **5 minutos restantes**: `Alert` warning, uma vez, "5 minutes left" / "Submit your latest code for each challenge.
  Unsaved edits aren't kept."
- **Concluído**: card central com check `success`, "Assessment concluded", "Your submissions were saved and will be
  reviewed by the hiring team. There's nothing else to do here; you can close this page." e os fatos Assessment e
  Concluded. Sem os Desafios.

## Estados e mensagens

Toda visão de dados passa por carregando → erro → vazio → dados (ver `docs/CONVENTIONS.md`). Cópias específicas:

| Onde | Estado | Texto |
|---|---|---|
| Your assessments | vazio | "No assessments yet" / "Create the first one with the form. The catalog already has three challenges." |
| Candidates | vazio | "No candidates yet" / "Invite the first one with the form above. Their status shows up here." |
| Botões de envio | pendente | "Creating…", "Inviting…", "Running…", "Submitting…" com `loading` |

Erros da API, escolhidos por `errorCode(error)` e mostrados num `Alert` danger perto da ação:

| `code` | Título / texto |
|---|---|
| `validation_error` | "Check the fields" / a mensagem da API |
| `unknown_challenge` | "Couldn't create the assessment" / "One of the selected challenges is no longer in the catalog. Reload the page and pick again." |
| `invitation_already_exists` | "Already invited" / "<e-mail normalizado> already has an invitation to this assessment." (campos continuam preenchidos) |
| `not_found` (equipe) | "<Assessment\|Invitation> not found" / "It may have been a mistyped link." + link "Back to assessments" |
| `not_found` (Candidato) | "This invitation link isn't valid" / "Check that you copied the whole link, or ask the hiring team to send it again." |
| `invitation_concluded` | "Time is up" / "This assessment concluded at <hora>, so this submission wasn't accepted. Your earlier submissions are saved." + "Continue", que recarrega o status |
| `invitation_not_started`, `challenge_not_in_assessment` | a UI não oferece essas ações; se vierem, recarregue o status do Convite |
| rede (sem `code`) em Run | "Couldn't run your code" / "<mensagem>. Your code is still in the editor; try again." |

Tempo limite estourado não é erro da API: é o indicador de tempo esgotado do resultado. Mostre no lugar da lista de
casos um `Alert` danger "Time limit exceeded" / "Your code ran past the time limit, so every case failed. Look for an
infinite loop or a slower-than-needed solution."
