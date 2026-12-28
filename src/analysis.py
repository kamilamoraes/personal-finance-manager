import pandas as pd
from database import listar_transacoes
from pathlib import Path

def carregar_transacoes():
    transacoes = listar_transacoes(exibir=False)

    dados = [tuple(transacao) for transacao in transacoes]

    colunas = [
        "id",
        "descricao",
        "valor",
        "tipo",
        "data",
        "categoria"
    ]

    df = pd.DataFrame(dados, columns=colunas)

    df["valor"] = pd.to_numeric(df["valor"])
    df["data"] = pd.to_datetime(df["data"])

    return df

def resumo_financeiro():
    df = carregar_transacoes()

    receitas = df.loc[df["tipo"] == "receita", "valor"].sum()
    despesas = df.loc[df["tipo"] == "despesa", "valor"].sum()

    saldo = receitas - despesas
    quantidade = len(df)

    return {
        "total_receitas": receitas,
        "total_despesas": despesas,
        "saldo": saldo,
        "quantidade_transacoes": quantidade
    }

def despesas_por_categoria():
    df = carregar_transacoes()

    despesas = df[df["tipo"] == "despesa"]

    resultado = (
        despesas.groupby("categoria")["valor"]
        .sum()
        .sort_values(ascending=False)
    )

    return resultado

def resumo_mensal():
    df = carregar_transacoes()

    df["ano"] = df["data"].dt.year
    df["mes"] = df["data"].dt.month

    resultado = (
        df.groupby(["ano", "mes", "tipo"])["valor"]
        .sum()
        .unstack(fill_value=0)
    )

    if "receita" not in resultado.columns:
        resultado["receita"] = 0

    if "despesa" not in resultado.columns:
        resultado["despesa"] = 0

    resultado["saldo"] = (
        resultado["receita"] - resultado["despesa"]
    )

    return resultado.reset_index()

def exportar_dados():
    df = carregar_transacoes()
    despesas = despesas_por_categoria()
    mensal = resumo_mensal()

    caminho = Path(__file__).resolve().parent.parent / "data" / "Financial_Analysis.xlsx"

    with pd.ExcelWriter(caminho, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Transacoes", index=False)
        despesas.to_excel(writer, sheet_name="Despesas_Categoria")
        mensal.to_excel(writer, sheet_name="Resumo_Mensal", index=False)

    print("Arquivo Financial_Analysis.xlsx exportado com sucesso!")