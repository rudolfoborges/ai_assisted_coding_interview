# 02: Convidar Candidatos e acompanhar o status

**What to build:** a Equipe de contratação abre o detalhe de uma Avaliação, vê seus Desafios em ordem e convida um
Candidato informando nome e e-mail. A plataforma gera um link único de Convite, que a equipe copia e compartilha. A
lista de Convites mostra cada Candidato com seu status (Pendente, por enquanto), e a Avaliação mostra quantos Convites
estão em cada status, tanto no detalhe quanto na lista de Avaliações.

**Blocked by:** 01 (Montar uma Avaliação com Desafios do Catálogo)

**Status:** ready-for-agent

- [ ] Convidar grava nome e e-mail (sem espaços nas pontas e em minúsculas) e gera um token único, aleatório e seguro para URL.
- [ ] Convidar o mesmo e-mail duas vezes na mesma Avaliação é recusado com `invitation_already_exists`, inclusive com maiúsculas ou espaços diferentes; o mesmo e-mail em outra Avaliação é aceito.
- [ ] Nome vazio ou acima de 120 caracteres e e-mail inválido são recusados com `validation_error`; Avaliação inexistente com `not_found`.
- [ ] O status do Convite é derivado por uma única função do serviço (Pendente quando não iniciado), usada por todas as leituras.
- [ ] O detalhe da Avaliação mostra os Desafios em ordem, os contadores Pendente / Iniciado / Concluído e a lista de Convites com nome, e-mail, status (`Badge`) e botão de copiar o link.
- [ ] A lista de Avaliações mostra os contadores por status.
- [ ] O formulário "Invite candidate" tem campos rotulados, mostra o erro da API inline e limpa os campos após o sucesso.
- [ ] O seed adiciona um Convite Pendente à Avaliação de exemplo.
- [ ] Testes GraphQL cobrem o caminho feliz, o e-mail duplicado com variações, as validações e o `not_found`; teste REST cobre o caminho feliz e um erro; o e2e convida um Candidato e o vê como Pendente.
