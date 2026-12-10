# Avaliação técnica

Plataforma em que uma **Equipe de contratação** aplica **Desafios** de programação de forma assíncrona e compara
os **Candidatos** de uma mesma **Avaliação**. O termo em inglês, entre parênteses, é o usado no código, na API e na UI.

## Linguagem

### Pessoas

**Equipe de contratação** (`Hiring team`):
As pessoas da empresa que montam **Avaliações**, convidam **Candidatos** e revisam as **Notas**.
_Evite_: recrutador, empresa, admin

**Candidato** (`Candidate`):
A pessoa convidada a fazer uma **Avaliação** por meio de um **Convite**.
_Evite_: participante, usuário

### Montagem

**Avaliação** (`Assessment`):
Um conjunto ordenado de **Desafios** com uma **Duração**, aplicado aos **Candidatos** de uma mesma vaga.
_Evite_: prova, teste, assessment, vaga

**Desafio** (`Challenge`):
Um problema de programação do **Catálogo**, com enunciado, código inicial e **Casos de teste**.
_Evite_: questão, exercício, problema

**Dificuldade** (`Difficulty`):
O nível de um **Desafio** no **Catálogo**: Fácil, Médio ou Difícil.
_Evite_: nível, complexidade

**Catálogo** (`Catalog`):
O conjunto de **Desafios** disponíveis para montar uma **Avaliação**.
_Evite_: banco de questões, biblioteca

**Caso de teste** (`Test case`):
Uma entrada com a saída esperada, usada para conferir o código de um **Desafio**. É **visível** (o **Candidato**
vê e usa na **Execução**) ou **oculto** (só conta na **Nota**).
_Evite_: teste (sozinho), exemplo

**Duração** (`Duration`):
O tempo, em minutos, que o **Candidato** tem para fazer a **Avaliação**, contado a partir do início.
_Evite_: prazo, data-limite

### Aplicação

**Convite** (`Invitation`):
O vínculo entre um **Candidato** e uma **Avaliação**, acessado por um link único. Está **Pendente** (ainda não
iniciado), **Iniciado** (a **Duração** está correndo) ou **Concluído** (o **Candidato** concluiu ou a **Duração**
acabou; não aceita mais **Entregas**).
_Evite_: convocação, tentativa, sessão

**Execução** (`Run`):
Rodar o código do **Candidato** contra os **Casos de teste** visíveis de um **Desafio**, sem gerar **Entrega** nem **Nota**.
_Evite_: teste, rodada

**Entrega** (`Submission`):
O código que o **Candidato** envia para um **Desafio** dentro de um **Convite**. A mais recente é a que conta na **Nota**.
_Evite_: submissão, solução, resposta

### Resultado

**Nota** (`Score`):
O desempenho de 0 a 100 de um **Candidato**. Num **Desafio**, é o percentual de **Casos de teste** ocultos aprovados
na **Entrega**. Num **Convite**, é a média das notas dos **Desafios** da **Avaliação**.
_Evite_: pontuação, score, resultado
