# 01: Montar uma Avaliação com Desafios do Catálogo

**What to build:** a Equipe de contratação abre a página inicial, vê as Avaliações existentes e cria uma nova
Avaliação com título, Duração e Desafios escolhidos do Catálogo, na ordem em que os selecionou. A Avaliação criada
aparece na lista e não pode ser editada. O Catálogo já começa com três Desafios Python, um por Dificuldade, e há uma
Avaliação de exemplo. Antes disso, o slice `messages` sai da página inicial para uma rota própria, continuando a
funcionar como referência.

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [ ] O slice `messages` funciona na rota `/messages` e o e2e dele passa nessa rota; a página inicial é a área da equipe.
- [ ] O seed cria três Desafios (Fácil, Médio, Difícil), cada um com enunciado, nome da função, código inicial, 2 Casos de teste visíveis e de 3 a 5 ocultos, e uma Avaliação de exemplo.
- [ ] A query do Catálogo lista os Desafios com título e Dificuldade, e um Desafio pode ser lido com seu enunciado.
- [ ] Criar uma Avaliação grava título, Duração e a lista ordenada de Desafios; a lista de Avaliações mostra título, Duração e número de Desafios.
- [ ] Criar é recusado com `validation_error` quando: título vazio ou acima de 120 caracteres, Duração 14 ou 181 (15 e 180 são aceitas), lista de Desafios vazia, Desafio repetido.
- [ ] Criar com um Desafio inexistente é recusado com `unknown_challenge`.
- [ ] Não existe operação para editar nem excluir uma Avaliação.
- [ ] O formulário "New assessment" tem campos rotulados, mostra os Desafios com Dificuldade, numera a ordem de seleção, desabilita o envio enquanto inválido ou pendente e mostra o erro da API inline.
- [ ] A lista de Avaliações trata carregando, erro, vazio e dados.
- [ ] Testes GraphQL cobrem o caminho feliz e cada erro acima; teste REST cobre o caminho feliz e um erro; o e2e cria uma Avaliação e a vê na lista.
