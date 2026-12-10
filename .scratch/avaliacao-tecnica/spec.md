# Spec: Avaliação técnica assíncrona

**Status:** ready-for-agent

Vocabulário: `GLOSSARY.md`. Decisão de execução de código: `docs/adr/0001-executar-codigo-do-candidato-em-subprocesso.md`.

## Problem Statement

A **Equipe de contratação** que contrata pessoas desenvolvedoras faz a triagem técnica à mão. Ela manda um exercício
por e-mail, recebe respostas em formatos diferentes, roda e corrige cada uma sozinha e compara candidatos com critérios
que mudam de pessoa para pessoa. Isso consome horas de quem revisa e deixa a decisão de quem avança pouco consistente.

## Solution

Uma plataforma em que a **Equipe de contratação** monta uma **Avaliação** com **Desafios** do **Catálogo**, gera um
link de **Convite** para cada **Candidato** e acompanha quem iniciou e quem concluiu. O **Candidato** faz a **Avaliação**
no navegador, dentro da **Duração**: lê os enunciados, executa o código contra **Casos de teste** visíveis e envia cada
**Entrega**. A plataforma corrige cada **Entrega** com **Casos de teste** ocultos, iguais para todos, e mostra à equipe
uma lista dos **Candidatos** ordenada pela **Nota**, com o código entregue e os casos que passaram ou falharam.
O sinal de valor: a equipe decide quem avança sem corrigir nada à mão e com o mesmo critério para todos.

## User Stories

### Montar a Avaliação

1. Como membro da Equipe de contratação, quero ver o Catálogo de Desafios com título e Dificuldade, para escolher desafios adequados à vaga.
2. Como membro da Equipe de contratação, quero ler o enunciado de um Desafio antes de escolhê-lo, para saber o que o Candidato vai resolver.
3. Como membro da Equipe de contratação, quero criar uma Avaliação com título, Duração e Desafios escolhidos, para aplicar a mesma prova a todos os Candidatos da vaga.
4. Como membro da Equipe de contratação, quero definir a ordem dos Desafios, para começar pelo mais fácil.
5. Como membro da Equipe de contratação, quero ser impedido de criar uma Avaliação sem Desafios, com Desafio repetido ou com Duração fora de 15 a 180 minutos, para não aplicar uma prova inválida.
6. Como membro da Equipe de contratação, quero que a Avaliação não mude depois de criada, para que todos os Candidatos sejam avaliados pelas mesmas regras.
7. Como membro da Equipe de contratação, quero ver a lista das Avaliações com Duração, número de Desafios e quantos Convites estão em cada status, para saber como anda cada processo.

### Convidar e acompanhar

8. Como membro da Equipe de contratação, quero convidar um Candidato informando nome e e-mail, para que ele possa fazer a Avaliação.
9. Como membro da Equipe de contratação, quero copiar o link único do Convite, para enviá-lo ao Candidato pelo canal que eu já uso.
10. Como membro da Equipe de contratação, quero ser impedido de convidar o mesmo e-mail duas vezes para a mesma Avaliação, mesmo com maiúsculas ou espaços diferentes, para não duplicar Candidatos.
11. Como membro da Equipe de contratação, quero ver quantos Convites estão Pendentes, Iniciados e Concluídos, para saber quem ainda não começou e quem já terminou.
12. Como membro da Equipe de contratação, quero ver o status de cada Convite na lista, para cobrar quem ainda não começou.

### Fazer a Avaliação

13. Como Candidato, quero abrir o link do Convite e ver o título, o número de Desafios e a Duração antes de começar, para me preparar.
14. Como Candidato, quero que o tempo só comece a contar quando eu clicar em "Iniciar", para escolher a hora em que faço a Avaliação.
15. Como Candidato, quero ver quanto tempo resta numa contagem regressiva, para administrar o tempo.
16. Como Candidato, quero que recarregar a página não reinicie nem pause o relógio, para não perder o que já fiz e não ter vantagem sobre os outros.
17. Como Candidato, quero navegar entre os Desafios da Avaliação na ordem definida, para resolvê-los na ordem que eu quiser.
18. Como Candidato, quero ler o enunciado, a assinatura da função e os Casos de teste visíveis de cada Desafio, para entender o que resolver.
19. Como Candidato, quero escrever código Python num editor que já traz o código inicial, para não começar do zero.
20. Como Candidato, quero executar meu código contra os Casos de teste visíveis quantas vezes quiser, para conferir minha solução antes de enviar.
21. Como Candidato, quero ver, para cada caso visível, o valor esperado e o obtido ou o erro, para corrigir meu código.
22. Como Candidato, quero ver a mensagem "Tempo limite excedido" quando meu código demora demais, para saber que há um laço infinito ou uma solução lenta.
23. Como Candidato, quero enviar meu código de um Desafio e ver "Entrega recebida", para saber que ele foi registrado.
24. Como Candidato, quero poder reenviar um Desafio enquanto houver tempo, sabendo que vale a última Entrega, para melhorar minha solução.
25. Como Candidato, quero que, ao voltar a um Desafio, o editor mostre minha última Entrega, para continuar de onde parei.
26. Como Candidato, quero concluir a Avaliação antes do fim da Duração, para encerrar quando terminar.
27. Como Candidato, quero que a Avaliação seja concluída sozinha quando a Duração acabar, valendo o que já enviei, para não depender de clicar a tempo.
28. Como Candidato, quero ver "Avaliação concluída" ao abrir o link depois de concluir, para saber que não há mais nada a fazer.
29. Como Candidato, quero ser impedido de enviar depois do fim da Duração com uma mensagem clara, para entender por que a Entrega foi recusada.

### Corrigir

30. Como membro da Equipe de contratação, quero que cada Entrega seja corrigida com Casos de teste ocultos iguais para todos, para comparar Candidatos com o mesmo critério.
31. Como membro da Equipe de contratação, quero que a nota de um Desafio seja o percentual de casos ocultos aprovados, para valorizar soluções parciais.
32. Como membro da Equipe de contratação, quero que a Nota do Convite seja a média dos Desafios, contando 0 para Desafio sem Entrega, para que não enviar tenha custo.
33. Como membro da Equipe de contratação, quero que um caso que lança exceção reprove só aquele caso, e que o tempo limite estourado reprove todos os casos daquela Entrega, para que a Nota reflita o comportamento real do código.
34. Como membro da Equipe de contratação, quero que o Candidato não veja os casos ocultos nem a própria Nota, para que ele não ajuste a solução aos testes.

### Revisar

35. Como membro da Equipe de contratação, quero ver os Convites de uma Avaliação ordenados pela Nota, da maior para a menor, com os não Concluídos no fim, para ver primeiro os melhores.
36. Como membro da Equipe de contratação, quero ver a nota de cada Desafio ao lado da Nota total, para entender onde cada Candidato foi bem ou mal.
37. Como membro da Equipe de contratação, quero que a Nota só apareça quando o Convite estiver Concluído, para não comparar resultados parciais.
38. Como membro da Equipe de contratação, quero abrir um Convite Concluído e ver, por Desafio, o código entregue e quais casos ocultos passaram ou falharam, para embasar a decisão de avanço.
39. Como membro da Equipe de contratação, quero ver claramente quando um Desafio ficou sem Entrega, para não confundir com uma Entrega que tirou 0.

### Demo

40. Como membro da Equipe de contratação, quero que a plataforma já comece com Desafios no Catálogo e uma Avaliação de exemplo com Convites em cada status, para ver o fluxo sem preparar nada.

## Implementation Decisions

### Modelo de dados

- **Desafio** (`Challenge`): título, Dificuldade (`easy`, `medium`, `hard`), enunciado em texto, nome da função,
  código inicial, e duas listas de Casos de teste (visíveis e ocultos) guardadas em coluna JSON. Cada Caso de teste é
  `{args: [...], expected: ...}`. O Catálogo é só leitura e vem do seed.
- **Avaliação** (`Assessment`): título (1 a 120 caracteres), Duração em minutos (15 a 180), data de criação e a lista
  ordenada de Desafios numa tabela de associação com posição. Não há edição nem exclusão.
- **Convite** (`Invitation`): Avaliação, nome do Candidato (1 a 120), e-mail (guardado sem espaços e em minúsculas),
  token único aleatório e seguro para URL, data de criação, `started_at` e `finished_at` opcionais. Unicidade de
  (Avaliação, e-mail) no banco e no serviço.
- **Entrega** (`Submission`): Convite, Desafio, código (até `CODE_MAX_LENGTH` = 20 000 caracteres, constante espelhada
  no frontend), casos ocultos aprovados, total de casos, resultado por caso (JSON) e data do envio. Uma linha por
  (Convite, Desafio): reenviar substitui a anterior.

### Status do Convite (derivado, nunca gravado)

- **Pendente**: `started_at` vazio.
- **Concluído**: `finished_at` preenchido **ou** agora ≥ `started_at` + Duração. No instante exato do fim da Duração o
  Convite já está Concluído.
- **Iniciado**: os demais casos.
- O fim efetivo é `finished_at` ou `started_at` + Duração, o que vier primeiro. Não há job em segundo plano: o status é
  calculado a cada leitura, numa única função do serviço que todos usam.

### Nota

- Nota de um Desafio = 100 × casos ocultos aprovados ÷ total de casos ocultos, calculada no momento do envio.
- Nota do Convite = média simples das notas de todos os Desafios da Avaliação; Desafio sem Entrega vale 0.
- Notas são expostas com uma casa decimal e só quando o Convite está Concluído (antes disso vêm nulas).

### Execução de código (ver ADR 0001)

- Um módulo sem banco expõe uma única operação: rodar código contra uma lista de Casos de teste, dado o nome da função
  e um tempo limite, devolvendo, por caso, se passou, o valor obtido e a mensagem de erro, além de um indicador de
  tempo esgotado.
- Cada chamada abre **um** subprocesso Python num diretório temporário. Um script harness recebe código e casos pela
  entrada padrão, executa o código, chama a função uma vez por caso e devolve o resultado em JSON. O que o código do
  Candidato imprime é isolado para não corromper o resultado e não é mostrado.
- A comparação é `==` entre o retorno serializado em JSON e o esperado. Retorno não serializável reprova o caso com
  mensagem de erro. Função ausente ou erro de sintaxe reprova todos os casos com a mensagem do erro.
- Exceção num caso reprova só aquele caso. Se o subprocesso passar do tempo limite, todos os casos daquela chamada
  reprovam com "Time limit exceeded".
- O tempo limite vem de uma configuração lida do ambiente (`CODE_RUN_TIMEOUT_SECONDS`, padrão 5).

### Serviços (regras só aqui, compartilhadas por REST e GraphQL)

- **Catálogo**: listar Desafios; buscar um Desafio.
- **Avaliação**: criar (valida título, Duração, pelo menos 1 Desafio, nenhum repetido, todos existentes); listar com
  contagem de Convites por status; buscar uma com seus Desafios, contadores e Convites ordenados para revisão
  (Concluídos por Nota decrescente, depois Iniciados, depois Pendentes; empate por nome).
- **Convite**: criar; buscar por id (visão da equipe) e por token (visão do Candidato); iniciar; executar; enviar; concluir.
  - Iniciar um Convite já Iniciado devolve o mesmo Convite sem reiniciar o relógio.
  - Executar, enviar e concluir exigem Convite Iniciado e um Desafio que pertença à Avaliação.
  - Executar roda os casos visíveis e não grava nada. Enviar roda os casos ocultos e grava a Entrega.

### Erros (envelope padrão, códigos específicos)

| Situação | Erro | Código |
|---|---|---|
| Título, nome, e-mail, Duração ou código inválidos; lista de Desafios vazia ou com repetição | `InvalidInputError` | `validation_error` |
| Desafio inexistente ao criar uma Avaliação | `InvalidInputError` | `unknown_challenge` |
| Avaliação, Convite (id ou token) ou Desafio inexistente | `NotFoundError` | `not_found` |
| Mesmo e-mail já convidado para a Avaliação | `ConflictError` | `invitation_already_exists` |
| Executar, enviar ou concluir um Convite Pendente | `BusinessRuleError` | `invitation_not_started` |
| Iniciar, executar, enviar ou concluir um Convite Concluído (por clique ou fim da Duração) | `BusinessRuleError` | `invitation_concluded` |
| Executar ou enviar um Desafio que não está na Avaliação | `BusinessRuleError` | `challenge_not_in_assessment` |

### GraphQL (usado pela UI)

- Queries: `challenges`, `assessments`, `assessment(id)`, `invitation(id)` (visão da equipe, com Entregas e resultados
  por caso), `candidateInvitation(token)` (visão do Candidato).
- Mutations: `createAssessment`, `createInvitation`, `startInvitation`, `runCode`, `submitCode`, `finishInvitation`,
  todas no formato `verbNoun(input: VerbNounInput!)`. As do Candidato recebem o token no input.
- Os tipos da visão do Candidato são separados dos da equipe e **não têm** campos de casos ocultos, de Nota nem de
  resultado de Entrega. `submitCode` devolve só a confirmação (Desafio e data do envio).
- `candidateInvitation` devolve título, número de Desafios, Duração, status e, quando Iniciado, o fim previsto e os
  Desafios com enunciado, nome da função, casos visíveis e o código da última Entrega (ou o código inicial).

### REST (para integrações)

Espelha as mesmas operações sobre as mesmas funções de serviço: Catálogo, Avaliações e seus Convites, detalhe do
Convite e as ações do Candidato por token (iniciar, executar, enviar, concluir).

### Frontend (UI em inglês, como o slice `messages`)

- **Área da equipe** na página inicial: lista de Avaliações e formulário "New assessment" (título, Duração e seleção
  dos Desafios do Catálogo com Dificuldade; a ordem é a ordem de seleção, mostrada numerada). O slice `messages` sai
  da página inicial para uma rota própria e seu e2e acompanha a mudança.
- **Detalhe da Avaliação**: contadores por status, formulário "Invite candidate" (nome, e-mail), lista ordenada para
  revisão com status (`Badge`), Notas, botão de copiar o link e acesso ao detalhe de cada Convite Concluído.
- **Detalhe do Convite**: por Desafio, a nota, o código entregue (ou "No submission") e cada caso oculto com passou/falhou.
- **Página do Candidato** pelo link do Convite: tela de início com "Start"; depois, abas dos Desafios, enunciado, casos
  visíveis, editor, botões "Run" e "Submit", resultado da Execução, contagem regressiva e "Finish assessment"; ao fim,
  a tela "Assessment concluded". Quando a contagem chega a zero a página recarrega o status do servidor.
- O editor é um `<textarea>` monoespaçado (não há dependência de editor de código no projeto).
- Toda visão de dados trata carregando → erro → vazio → dados, e os erros da API aparecem inline.

### Seed

Três Desafios Python, um por Dificuldade, cada um com 2 casos visíveis e de 3 a 5 ocultos. Uma Avaliação de exemplo
com três Convites: um Pendente, um Iniciado e um Concluído com Entregas e Nota.

## Testing Decisions

- Um bom teste exercita comportamento externo pelo seam mais alto possível e não conhece detalhes internos: chama a
  operação como a UI chama e confere a resposta e o código de erro.
- **Seams acordados**:
  1. **Operações GraphQL que a UI usa** (fixture `graphql`; precedente: `test_messages_graphql.py`). É o seam principal:
     montar Avaliação, convidar, iniciar, executar, enviar, concluir e revisar, com os códigos de erro da tabela.
     A execução de código é testada por aqui com código Python real (passa, resposta errada, exceção, laço infinito),
     sem substituir o subprocesso.
  2. **Funções de serviço** só para regras com muitas bordas (precedente: convenção `test_<feature>_service.py`):
     status derivado no tempo, cálculo da Nota e ordenação da revisão.
  3. **Playwright** para a jornada principal (precedente: `frontend/e2e/messages.spec.ts`): a equipe cria a Avaliação
     e convida; o Candidato abre o link, executa, envia e conclui; a equipe vê a Nota.
- **REST**: um módulo menor com o caminho feliz e um código de erro por endpoint, porque as regras já estão provadas
  nos seams 1 e 2 (precedente: `test_messages_rest.py`).
- **Tempo** sem relógio falso: o teste cria um Convite iniciado no passado com a factory (precedente: `minutes_ago`).
- **Tempo limite**: o `conftest` baixa `CODE_RUN_TIMEOUT_SECONDS` para cerca de 1 s, para o teste do laço infinito ser rápido.
- **Bordas obrigatórias**: Duração 14, 15, 180 e 181; lista de Desafios vazia e com repetição; e-mail duplicado com
  maiúsculas e espaços; Convite exatamente no fim da Duração e um instante antes; todos os casos ocultos aprovados
  (100), nenhum (0) e parcial; Desafio sem Entrega contando 0; reenvio substituindo a Entrega anterior; Nota nula
  antes de Concluído; a visão do Candidato sem casos ocultos nem Nota.
- Dados de teste via `tests/factories.py` (`make_<model>(db, **overrides)`).

## Out of Scope

- Login, perfis e mais de uma empresa: a área da equipe fica aberta e o Candidato entra só pelo link.
- Entidade Vaga: a Avaliação agrupa os Candidatos comparados.
- Criar, editar ou excluir Desafios; busca ou filtro no Catálogo.
- Editar ou excluir uma Avaliação depois de criada.
- Outras linguagens além de Python.
- Sandbox seguro para o código do Candidato (ver ADR 0001).
- Data-limite do Convite: só existe a Duração.
- Pesos por Desafio.
- Envio de e-mail; cancelar ou reemitir Convite.
- Salvar rascunho do código não enviado.
- Mostrar ao Candidato o que o código imprime, a Nota ou os casos ocultos.
- Editor com destaque de sintaxe (exigiria uma dependência nova).
- Registrar na plataforma a decisão de avanço do Candidato.

## Further Notes

- Lacunas para produção: autenticação da equipe, execução isolada em container ou serviço dedicado (ADR 0001),
  Postgres com migrations, envio do Convite por e-mail e limite de Execuções por minuto.
- O status derivado sem job significa que um Convite "vira" Concluído no momento em que alguém o lê depois do fim da
  Duração. Todas as regras e telas usam a mesma função de status, para que REST, GraphQL e a UI nunca discordem.
