# Agenda Médica - Desafio Técnico Time Saver

Uma aplicação web simples para visualização de agendamentos médicos, desenvolvida como solução para o desafio técnico da Time Saver.

## 🚀 Tecnologias Utilizadas

* **Backend:** Python com Flask.
* **Banco de Dados:** SQLite (com Werkzeug para hash de senhas).
* **Frontend:** HTML/CSS e Tabulator JS para renderização e filtragem da tabela.
* **Testes:** Pytest.
* **Infraestrutura:** Docker e Docker Compose.

## ⚙️ Instruções para Executar o Projeto com Docker

Certifique-se de ter o Docker e o Docker Compose instalados na sua máquina.

1. Clone este repositório.
2. Acesse a pasta raiz do projeto pelo terminal.
3. Execute o comando abaixo para construir e iniciar o container:

```bash
docker compose up --build

🔑 Credenciais do Usuário de Teste
O banco de dados SQLite já é gerado e populado automaticamente com um usuário inicial caso seja executado o arquivo seed.py. Se estiver usando o Docker, o banco de dados já está pronto para uso com as credenciais:

Usuário: admin

Senha: senha123

💻 Exemplos de Uso
Login: Insira as credenciais acima na tela inicial.

Visualização: Após o login, a tabela carregará automaticamente os dados de uma API mockada internamente.

Filtro: Utilize o campo de busca no topo da tabela para pesquisar simultaneamente por Nome do Paciente, CPF ou Médico.

🧠 Decisões Técnicas e Limitações Conhecidas
Simplicidade e Agilidade: O Flask foi escolhido por ser um microframework ágil, ideal para entregar endpoints HTTP e renderizar templates rapidamente sem a complexidade de ferramentas maiores.

API Mockada: A API foi simulada em uma rota interna (/api/agendamentos) que retorna um JSON. A rota principal de visualização faz uma requisição HTTP real para esse endpoint para simular um ambiente de microsserviços.

Tratamento de Falhas: Foram implementados blocos try/except nas conexões de banco e requisições HTTP. Caso a API fique indisponível, a aplicação não quebra e exibe uma mensagem amigável ao usuário, registrando o erro tecnicamente via logging.

Frontend Prático: O uso do Tabulator via CDN permitiu uma renderização robusta de dados em tabela com paginação e filtros nativos de forma extremamente leve, sem necessidade de configurar bundlers (como Webpack ou Vite).