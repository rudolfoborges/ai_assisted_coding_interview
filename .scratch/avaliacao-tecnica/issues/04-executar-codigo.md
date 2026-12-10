# 04: Executar código contra os Casos de teste visíveis

**What to build:** o Candidato escreve Python no editor e clica em "Run". A plataforma roda o código num subprocesso
do backend (ADR 0001) contra os Casos de teste visíveis do Desafio e mostra, para cada caso, se passou, o valor
esperado e o obtido, ou o erro. Um código lento ou em laço infinito mostra "Time limit exceeded". A Execução não grava
nada e pode ser repetida quantas vezes o Candidato quiser.

**Blocked by:** 03 (Candidato abre o Convite e inicia a Avaliação)

**Status:** ready-for-agent

- [ ] Um módulo sem banco roda código contra uma lista de Casos de teste, dados o nome da função e o tempo limite, num único subprocesso por chamada, e devolve por caso: passou, valor obtido e mensagem de erro, mais o indicador de tempo esgotado.
- [ ] A comparação é `==` entre o retorno serializado em JSON e o esperado; retorno não serializável reprova o caso com mensagem.
- [ ] Exceção num caso reprova só aquele caso; erro de sintaxe ou função ausente reprova todos os casos com a mensagem do erro.
- [ ] Passar do tempo limite reprova todos os casos com "Time limit exceeded"; o tempo limite vem de `CODE_RUN_TIMEOUT_SECONDS` (padrão 5), e os testes o baixam para cerca de 1 s.
- [ ] O que o código do Candidato imprime não corrompe o resultado.
- [ ] Executar num Convite Pendente é recusado com `invitation_not_started`; num Desafio fora da Avaliação com `challenge_not_in_assessment`; código acima de `CODE_MAX_LENGTH` com `validation_error`.
- [ ] Executar roda só os casos visíveis e não cria Entrega.
- [ ] A página do Candidato tem o botão "Run", desabilitado enquanto roda, e mostra o resultado de cada caso visível ou o erro da API inline.
- [ ] Testes GraphQL cobrem, com código Python real: todos passam, resposta errada, exceção num caso, erro de sintaxe, laço infinito e cada erro de regra; teste REST cobre o caminho feliz e um erro; o e2e executa uma solução e vê os casos passarem.
