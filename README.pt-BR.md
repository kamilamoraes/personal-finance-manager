# Personal Finance Manager

Projeto de gerenciamento e análise de finanças pessoais desenvolvido com Python, SQL Server e Power BI.

## Sobre o Projeto

O Personal Finance Manager é um projeto voltado ao gerenciamento e à análise de transações financeiras pessoais. Ele combina uma aplicação em Python conectada a um banco de dados SQL Server com análises financeiras utilizando Pandas e dashboards no Power BI.

O projeto foi desenvolvido para praticar programação em Python, bancos de dados relacionais, modelagem de dados, consultas SQL, análise e visualização de dados.

Language: [English](README.md)

## Tecnologias

- Python
- Pandas
- SQL Server
- pyodbc
- Power BI
- DAX
- Power Query
- Excel
- openpyxl
- Git e GitHub

## Estrutura do Projeto

```text
Personal-Finance-Manager/
├── src/
│   ├── main.py
│   ├── database.py
│   └── analysis.py
├── sql/
│   └── database.sql
├── data/
│   └── Personal_Finance_Manager_Dataset.xlsx
├── screenshots/
│   ├── financial-overview.png
│   └── spending-budget-analysis.png
├── PersonalFinanceManager.pbix
├── requirements.txt
├── .gitignore
├── README.md
└── README.pt-BR.md
```

## Aplicação em Python

A aplicação utiliza Python e a biblioteca pyodbc para se conectar ao SQL Server.

### Funcionalidades

- Cadastrar receitas.
- Cadastrar despesas.
- Listar transações financeiras com suas respectivas categorias.
- Consultar o saldo financeiro atual.
- Validar valores, datas e categorias informadas.
- Armazenar e consultar informações financeiras no SQL Server.
- Gerar identificadores automaticamente por meio de IDENTITY no SQL Server.

## Análise de Dados com Pandas

O módulo `analysis.py` utiliza Pandas para processar e analisar os dados financeiros armazenados no SQL Server.

### Funcionalidades

- Carregar transações financeiras em DataFrames.
- Calcular o total de receitas e despesas.
- Calcular o saldo financeiro.
- Agrupar despesas por categoria.
- Gerar resumos financeiros mensais.
- Exportar os resultados para um arquivo Excel.

O arquivo `Financial_Analysis.xlsx` é gerado na pasta `data/` e contém três planilhas:

- `Transacoes`: registros financeiros.
- `Despesas_Categoria`: despesas agrupadas por categoria.
- `Resumo_Mensal`: receitas, despesas e saldo por mês.

## Dashboards no Power BI

O projeto inclui duas páginas de relatório no Power BI, desenvolvidas com um conjunto de dados financeiros fictícios que contém informações de transações e orçamentos de 2026.

### 1. Visão Geral Financeira

Apresenta uma visão geral da situação financeira, incluindo:

- Total de receitas.
- Total de despesas.
- Saldo.
- Taxa de economia.
- Receitas e despesas mensais.
- Saldo mensal.
- Distribuição de despesas por categoria.
- Filtro por mês.

### 2. Análise de Despesas e Orçamento

Tem como foco os padrões de gastos e o acompanhamento do orçamento, incluindo:

- Orçamento total.
- Total de despesas.
- Orçamento restante.
- Utilização do orçamento.
- Orçamento versus despesas por categoria.
- Despesas mensais.
- Distribuição do orçamento por categoria.
- Filtro por mês.

## Dados e Modelagem

Os dashboards do Power BI utilizam um conjunto de dados fictícios armazenado em:

`data/Personal_Finance_Manager_Dataset.xlsx`

O modelo inclui dimensões de data e categoria relacionadas às tabelas de transações e orçamento. Foram criadas medidas com DAX para calcular indicadores financeiros e alimentar os elementos visuais dos relatórios.

O conjunto de dados utilizado pelos dashboards é mantido separado dos registros armazenados no SQL Server pela aplicação Python.

## Banco de Dados

A aplicação em Python utiliza um banco de dados SQL Server chamado `PersonalFinanceManager`.

O script de criação e estruturação do banco está localizado em:

`sql/database.sql`

O banco utiliza chaves primárias, chave estrangeira e restrições de integridade para manter a consistência dos registros.

## Como Executar a Aplicação Python

1. Certifique-se de que o Python e o SQL Server estejam instalados e em execução.
2. Configure o banco de dados executando o arquivo `sql/database.sql`.
3. Certifique-se de ter instalado o ODBC Driver 17 for SQL Server.
4. Instale as dependências do projeto:

```bash
pip install -r requirements.txt
```

5. Execute a aplicação a partir da pasta raiz do projeto:

```bash
python src/main.py
```

### Executar as análises financeiras

Para consultar o resumo financeiro:

```bash
python -c "import sys; sys.path.append('src'); from analysis import resumo_financeiro; print(resumo_financeiro())"
```

Para gerar o arquivo Excel com as análises:

```bash
python -c "import sys; sys.path.append('src'); from analysis import exportar_dados; exportar_dados()"
```

## Objetivos de Aprendizagem

Este projeto foi desenvolvido para praticar:

- Programação em Python.
- SQL e conceitos de bancos de dados relacionais.
- Integração entre Python e SQL Server.
- Modelagem de dados.
- Análise e preparação de dados com Pandas.
- Exportação e manipulação de arquivos Excel.
- Power BI, DAX e Power Query.
- Git e GitHub.

## Melhorias Futuras

- Melhorar a interface da aplicação Python.
- Expandir os recursos de relatórios financeiros.
- Ampliar as funcionalidades de análise de dados e dos dashboards.

## Status

**Concluído.**

Desenvolvido como parte dos meus estudos em Engenharia de Software.