Personal Finance Manager
Projeto de gerenciamento e análise de finanças pessoais desenvolvido com Python, SQL Server e Power BI.
Sobre o Projeto
O Personal Finance Manager é um projeto voltado ao gerenciamento e à análise de transações financeiras pessoais. Ele combina uma aplicação em Python conectada a um banco de dados SQL Server com dashboards no Power BI para análise financeira e acompanhamento de orçamento.

O projeto foi desenvolvido para praticar programação em Python, bancos de dados relacionais, modelagem de dados, consultas SQL e visualização de dados.

Language: [English](README.md)
Tecnologias
- Python
- SQL Server
- pyodbc
- Power BI
- DAX
- Power Query
- Excel
- Git e GitHub
Estrutura do Projeto
Personal-Finance-Manager/
├── src/
│   ├── main.py
│   └── database.py
├── sql/
│   └── database.sql
├── data/
│   └── Financial_Dataset.xlsx
├── screenshots/
│   ├── financial-overview.png
│   └── spending-budget-analysis.png
├── PersonalFinanceManager.pbix
├── .gitignore
├── README.md
└── README.pt-BR.md
Aplicação em Python
A aplicação em Python utiliza a biblioteca pyodbc para se conectar ao SQL Server.
Funcionalidades
- Cadastrar receitas
- Cadastrar despesas
- Listar transações financeiras
- Calcular o saldo atual
- Armazenar e consultar informações financeiras no SQL Server
Dashboards no Power BI
O projeto inclui duas páginas de relatório no Power BI, desenvolvidas com um conjunto de dados financeiros fictícios que contém informações de transações e orçamentos de 2026.
1. Visão Geral Financeira
Apresenta uma visão geral da situação financeira, incluindo:
- Total de receitas
- Total de despesas
- Saldo
- Taxa de economia
- Receitas e despesas mensais
- Saldo mensal
- Distribuição de despesas por categoria
- Filtro por mês

2. Análise de Despesas e Orçamento
Tem como foco os padrões de gastos e o acompanhamento do orçamento, incluindo:
- Orçamento total
- Total de despesas
- Orçamento restante
- Utilização do orçamento
- Orçamento versus despesas por categoria
- Despesas mensais
- Distribuição do orçamento por categoria
- Filtro por mês

Dados e Modelagem
O relatório do Power BI utiliza um conjunto de dados armazenado em data/Financial_Dataset.xlsx.

O modelo inclui dimensões de data e categoria relacionadas às tabelas de transações e orçamento. Foram criadas medidas com DAX para calcular indicadores financeiros e alimentar os elementos visuais dos relatórios.
Banco de Dados
A aplicação em Python utiliza um banco de dados SQL Server chamado PersonalFinanceManager.

O script de criação do banco está localizado em:
sql/database.sql
Como Executar a Aplicação Python
1. Certifique-se de que o SQL Server esteja instalado e em execução.
2. Crie o banco de dados PersonalFinanceManager executando o arquivo sql/database.sql.
3. Instale a dependência necessária:
   pip install pyodbc
4. Execute a aplicação a partir da pasta raiz do projeto:
   python src/main.py
Objetivos de Aprendizagem
Este projeto foi desenvolvido para praticar:
- Programação em Python
- SQL e conceitos de bancos de dados relacionais
- Integração entre Python e SQL Server
- Modelagem de dados
- Análise e visualização de dados
- Power BI, DAX e Power Query
- Git e GitHub
Melhorias Futuras
- Adicionar validação de dados e novas funcionalidades à aplicação
- Expandir os recursos de relatórios financeiros
- Melhorar a interface da aplicação Python
- Ampliar as funcionalidades de análise de dados e dos dashboards
Status
Em desenvolvimento

Desenvolvido como parte dos meus estudos em Engenharia de Software.