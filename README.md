# Personal Finance Manager

A personal finance management and analysis project developed with Python, SQL Server, Pandas, Excel, and Power BI.

## About the Project

Personal Finance Manager is a project focused on managing and analyzing personal financial transactions. It combines a Python application connected to a SQL Server database with data analysis using Pandas and Power BI dashboards for financial and budget analysis.

The project was developed to practice Python programming, relational databases, SQL queries, data analysis, and data visualization.

**Language:** [Português (Brasil)](README.pt-BR.md)

## Technologies

- Python
- SQL Server
- pyodbc
- Pandas
- Excel
- openpyxl
- Power BI
- DAX
- Power Query
- Git and GitHub

## Project Structure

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

## Python Application

The Python application uses pyodbc to connect to SQL Server.

### Features

- Register income transactions.
- Register expense transactions.
- List financial transactions with their respective categories.
- Calculate the current balance.
- Validate transaction values, dates, and categories.
- Store and retrieve financial information from SQL Server.
- Automatically generate transaction IDs using SQL Server IDENTITY.

## Financial Data Analysis with Pandas

The analysis module uses Pandas to retrieve and analyze financial transactions stored in SQL Server.

### Features

- Load financial transactions into a Pandas DataFrame.
- Calculate total income, total expenses, and balance.
- Analyze expenses by category.
- Generate monthly financial summaries.
- Export analysis results to an Excel workbook.

The exported file, `Financial_Analysis.xlsx`, contains three worksheets:

- `Transacoes`
- `Despesas_Categoria`
- `Resumo_Mensal`

## Power BI Dashboards

The project includes two Power BI report pages built using a fictional financial dataset containing transactions and budget information for 2026.

### 1. Financial Overview

Provides an overview of the financial situation, including:

- Total income
- Total expenses
- Balance
- Savings rate
- Monthly income and expenses
- Monthly balance
- Expense distribution by category
- Month filtering

### 2. Spending & Budget Analysis

Focuses on spending patterns and budget monitoring, including:

- Total budget
- Total expenses
- Remaining budget
- Budget utilization
- Budget versus actual expenses by category
- Monthly expenses
- Budget distribution by category
- Month filtering

## Data and Modeling

The Power BI report uses a dataset stored in `data/Personal_Finance_Manager_Dataset.xlsx`.

The model includes date and category dimensions connected to the transaction and budget tables. Measures were created with DAX to calculate financial indicators and support the report visuals.

The Power BI dataset is maintained separately from the SQL Server database used by the Python application.

## Database

The Python application uses a SQL Server database named `PersonalFinanceManager`.

The database script is located at:

`sql/database.sql`

The database includes primary key and foreign key relationships, as well as constraints to maintain data integrity.

## How to Run the Python Application

1. Make sure Python and SQL Server are installed and running.
2. Create the `PersonalFinanceManager` database by executing `sql/database.sql`.
3. Install Microsoft ODBC Driver 17 for SQL Server.
4. Install the required Python dependencies:

```bash
pip install -r requirements.txt
```

5. Run the application from the project root:

```bash
python src/main.py
```

### Run Financial Analysis

To calculate the financial summary:

```bash
python -c "import sys; sys.path.append('src'); from analysis import resumo_financeiro; print(resumo_financeiro())"
```

To export the financial analysis to Excel:

```bash
python -c "import sys; sys.path.append('src'); from analysis import exportar_dados; exportar_dados()"
```

## Learning Objectives

This project was developed to practice:

- Python programming
- SQL and relational database concepts
- Python and SQL Server integration
- Data validation and database integrity
- Data analysis with Pandas
- Excel data export
- Data modeling
- Power BI, DAX, and Power Query
- Git and GitHub

## Future Improvements

- Develop a graphical user interface for the Python application.
- Expand financial reporting capabilities.
- Add new analytical features and visualizations.

## Status

**Completed.**

Developed as part of my Software Engineering studies.