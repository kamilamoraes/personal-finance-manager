import pyodbc

def conectar_banco():
    conexao = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost;"
        "DATABASE=PersonalFinanceManager;"
        "Trusted_Connection=yes;"
    )

    return conexao

def listar_transacoes(exibir=True):
    conexao = conectar_banco()
    cursor = None

    try:
        cursor = conexao.cursor()
        cursor.execute("""
            SELECT
                transacoes.id,
                transacoes.descricao,
                transacoes.valor,
                transacoes.tipo,
                transacoes.data,
                categorias.nome
            FROM transacoes
            INNER JOIN categorias
                ON transacoes.categoria_id = categorias.id
            ORDER BY transacoes.data DESC
        """)

        transacoes = cursor.fetchall()

        if exibir:
            for transacao in transacoes:
                print(transacao)

        return transacoes

    finally:
        if cursor is not None:
            cursor.close()

        conexao.close()

def listar_categorias():
    conexao = conectar_banco()
    cursor = None

    try:
        cursor = conexao.cursor()
        cursor.execute("SELECT id, nome FROM categorias ORDER BY id")

        return cursor.fetchall()

    finally:
        if cursor is not None:
            cursor.close()

        conexao.close()

def adicionar_transacao(descricao, valor, tipo, data, categoria_id):
    conexao = conectar_banco()
    cursor = None

    try:
        cursor = conexao.cursor()

        cursor.execute(
            "INSERT INTO transacoes(descricao, valor, tipo, data, categoria_id) "
            "VALUES (?, ?, ?, ?, ?)",
            descricao,
            valor,
            tipo,
            data,
            categoria_id
        )

        conexao.commit()
        print("Transação adicionada com sucesso!")

    except Exception:
        conexao.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        conexao.close()

def consultar_saldo():
    conexao = conectar_banco()
    cursor = None

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT
                SUM(CASE WHEN tipo = 'receita' THEN valor ELSE 0 END) -
                SUM(CASE WHEN tipo = 'despesa' THEN valor ELSE 0 END)
            FROM transacoes
        """)

        saldo = cursor.fetchone()[0]

        return saldo

    finally:
        if cursor is not None:
            cursor.close()

        conexao.close()

    return saldo
