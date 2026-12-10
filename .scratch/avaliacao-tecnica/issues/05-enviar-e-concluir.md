# 05: Enviar Entregas e concluir a Avaliação

**What to build:** o Candidato clica em "Submit" num Desafio e vê "Entrega recebida". A plataforma corrige o código
com os Casos de teste ocultos e guarda a Entrega com sua nota, sem mostrá-la ao Candidato. Ele pode reenviar enquanto
houver tempo, e vale a última Entrega, que o editor mostra ao voltar ao Desafio. Ao clicar em "Finish assessment", ou
quando a Duração acaba, o Convite fica Concluído: o link passa a mostrar "Assessment concluded" e nada mais é aceito.

**Blocked by:** 04 (Executar código contra os Casos de teste visíveis)

**Status:** ready-for-agent

- [ ] Enviar roda os casos ocultos e grava a Entrega com o código, os casos aprovados, o total e o resultado por caso; a nota do Desafio é 100 × aprovados ÷ total.
- [ ] Reenviar o mesmo Desafio substitui a Entrega anterior (uma por Desafio em cada Convite).
- [ ] A resposta de enviar traz só a confirmação (Desafio e data do envio), sem nota nem casos ocultos.
- [ ] Na visão do Candidato, cada Desafio traz o código da última Entrega, ou o código inicial se não houver Entrega.
- [ ] Concluir grava o fim e o Convite passa a Concluído; concluir um Convite Pendente é recusado com `invitation_not_started`.
- [ ] Iniciar, executar, enviar ou concluir um Convite Concluído, por clique ou por fim da Duração, é recusado com `invitation_concluded`; no instante exato do fim da Duração o envio já é recusado.
- [ ] Enviar num Convite Pendente é recusado com `invitation_not_started`; num Desafio fora da Avaliação com `challenge_not_in_assessment`.
- [ ] A página do Candidato tem "Submit" (mostra "Entrega recebida") e "Finish assessment"; quando a contagem chega a zero, recarrega o status; o link de um Convite Concluído mostra "Assessment concluded" sem os Desafios.
- [ ] A área da equipe mostra o Convite como Concluído e atualiza os contadores.
- [ ] O seed adiciona um Convite Concluído com Entregas à Avaliação de exemplo.
- [ ] Testes GraphQL cobrem enviar (todos, nenhum e parte dos casos ocultos), reenviar, concluir e cada erro acima, com o fim da Duração via início no passado; teste REST cobre enviar e um erro; o e2e envia uma solução e conclui a Avaliação.
