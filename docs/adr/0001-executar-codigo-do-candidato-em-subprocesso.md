# Executar o código do candidato num subprocesso do backend

O código Python do **Candidato**, tanto na **Execução** quanto na **Entrega**, roda no backend num subprocesso Python
com tempo limite e diretório temporário próprio. A correção precisa acontecer no servidor para que a **Nota** seja
confiável, e um subprocesso não exige dependência nem infraestrutura nova. **Isto não é um sandbox seguro:** o código
roda com as permissões do backend. É aceitável num MVP com candidatos convidados, mas não em produção.

## Opções consideradas

- **Pyodide no navegador**: dependência nova, e a **Nota** continuaria precisando ser calculada no servidor, porque o
  navegador do candidato não é confiável.
- **Serviço externo (Judge0 ou similar)**: isolamento de verdade e várias linguagens, mas exige subir e operar outro serviço.

## Consequências

Antes de ir para produção, a execução passa para um ambiente isolado (container sem rede, com limite de CPU e memória,
ou um serviço como o Judge0). O resto do sistema só depende da interface "rodar este código contra estes Casos de teste".
