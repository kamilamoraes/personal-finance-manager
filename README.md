Personal Finance Manager
A personal finance management project developed with Python, SQL Server, and Power BI.
About the Project
Personal Finance Manager is a project focused on managing and analyzing personal financial transactions. It combines a Python application connected to a SQL Server database with Power BI dashboards for financial and budget analysis.

The project was developed to practice Python programming, relational databases, data modeling, SQL queries, and data visualization.

Language: [Português (Brasil)](README.pt-BR.md)
Technologies
- Python
- SQL Server
- pyodbc
- Power BI
- DAX
- Power Query
- Excel
- Git and GitHub
Project Structure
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
Python Application
The Python application uses pyodbc to connect to SQL Server.
Features
- Register income transactions
- Register expense transactions
- List financial transactions
- Calculate the current balance
- Store and retrieve financial information from SQL Server
Power BI Dashboards
The project includes two Power BI report pages built using a fictional financial dataset containing transactions and budget information for 2026.
1. Financial Overview
Provides an overview of the financial situation, including:
- Total income
- Total expenses
- Balance
- Savings rate
- Monthly income and expenses
- Monthly balance
- Expense distribution by category
- Month filtering

2. Spending & Budget Analysis
Focuses on spending patterns and budget monitoring, including:
- Total budget
- Total expenses
- Remaining budget
- Budget utilization
- Budget versus actual expenses by category
- Monthly expenses
- Budget distribution by category
- Month filtering

Data and Modeling
The Power BI report uses a dataset stored in data/Financial_Dataset.xlsx.

The model includes date and category dimensions connected to the transaction and budget tables. Measures were created with DAX to calculate financial indicators and support the report visuals.
Database
The Python application uses a SQL Server database named PersonalFinanceManager.

The database script is located at:
sql/database.sql
How to Run the Python Application
1. Make sure SQL Server is installed and running.
2. Create the PersonalFinanceManager database by executing sql/database.sql.
3. Install the required dependency:
   pip install pyodbc
4. Run the application from the project root:
   python src/main.py
Learning Objectives
This project was developed to practice:
- Python programming
- SQL and relational database concepts
- Python and SQL Server integration
- Data modeling
- Data analysis and visualization
- Power BI, DAX, and Power Query
- Git and GitHub
Future Improvements
- Add input validation and additional application features
- Expand financial reporting capabilities
- Improve the Python application's user interface
- Extend the data analysis and dashboard functionality
Status
In progress

Developed as part of my Software Engineering studies.