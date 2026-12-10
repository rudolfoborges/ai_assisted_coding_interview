# 06: Revisar os resultados

**What to build:** no detalhe da Avaliação, a Equipe de contratação vê os Convites ordenados pela Nota, da maior para
a menor, com a nota de cada Desafio ao lado da Nota total; os não Concluídos ficam no fim, sem Nota. Ao abrir um
Convite Concluído, vê, por Desafio, a nota, o código entregue (ou "No submission") e cada Caso de teste oculto com
passou ou falhou. Com isso a equipe decide quem avança sem corrigir nada à mão.

**Blocked by:** 05 (Enviar Entregas e concluir a Avaliação)

**Status:** ready-for-agent

- [ ] A Nota do Convite é a média simples das notas de todos os Desafios da Avaliação, com 0 para Desafio sem Entrega, exposta com uma casa decimal.
- [ ] A Nota total e as notas por Desafio são nulas enquanto o Convite não está Concluído.
- [ ] A lista de revisão ordena Concluídos por Nota decrescente, depois Iniciados, depois Pendentes; empate por nome.
- [ ] O detalhe do Convite (visão da equipe) traz, por Desafio na ordem da Avaliação, a nota, o código da Entrega ou a ausência dela e o resultado de cada caso oculto; Convite inexistente responde `not_found`.
- [ ] O detalhe da Avaliação mostra a Nota total e as notas por Desafio de cada Convite Concluído, com link para o detalhe do Convite.
- [ ] A página de detalhe do Convite mostra o código em bloco monoespaçado, "No submission" quando não houve Entrega e cada caso oculto com `Badge` de passou ou falhou; trata carregando, erro e vazio.
- [ ] Testes de serviço cobrem a média (incluindo Desafio sem Entrega e Nota 0 e 100) e a ordenação; testes GraphQL cobrem a Nota nula antes de Concluído, o detalhe e o `not_found`; teste REST cobre o detalhe.
- [ ] O e2e da jornada completa passa: a equipe cria a Avaliação e convida; o Candidato abre o link, inicia, executa, envia e conclui; a equipe vê a Nota e o código entregue.
