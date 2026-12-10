# 03: Candidato abre o Convite e inicia a Avaliação

**What to build:** o Candidato abre o link do Convite e vê o título, o número de Desafios e a Duração. Ao clicar em
"Start", o relógio começa a contar e ele passa a ver a contagem regressiva, as abas dos Desafios na ordem da
Avaliação, o enunciado, o nome da função, os Casos de teste visíveis e o editor já com o código inicial. Recarregar a
página não reinicia nem pausa o relógio. Na área da equipe, o Convite aparece como Iniciado.

**Blocked by:** 02 (Convidar Candidatos e acompanhar o status)

**Status:** ready-for-agent

- [ ] A visão do Candidato por token mostra título, número de Desafios, Duração e status; token inexistente responde `not_found`.
- [ ] Enquanto Pendente, a visão do Candidato não traz os Desafios.
- [ ] Iniciar grava o início e o Convite passa a Iniciado; iniciar de novo devolve o mesmo Convite sem mudar o início.
- [ ] Quando Iniciado, a visão traz o fim previsto e os Desafios com enunciado, nome da função, casos visíveis e código inicial.
- [ ] Os tipos da visão do Candidato não têm campos de casos ocultos nem de Nota (verificado por teste).
- [ ] Um Convite com início há mais tempo que a Duração já é Concluído na leitura, e um instante antes ainda é Iniciado (teste de serviço com início no passado via factory).
- [ ] A página do Candidato mostra a tela de início com "Start" e, depois, a contagem regressiva, as abas, o enunciado, os casos visíveis e um editor monoespaçado rotulado; trata carregando e erro.
- [ ] A área da equipe mostra o Convite como Iniciado e atualiza os contadores.
- [ ] O seed adiciona um Convite Iniciado à Avaliação de exemplo.
- [ ] Testes GraphQL cobrem a visão Pendente, iniciar, iniciar de novo e o `not_found`; teste REST cobre iniciar; o e2e abre o link, inicia e vê o primeiro Desafio.
