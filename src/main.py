from database import listar_transacoes, adicionar_transacao, consultar_saldo, listar_categorias
from datetime import datetime

def solicitar_valor():
    while True:
        try:
            valor = float(input("Valor: "))

            if valor <= 0:
                print("O valor deve ser maior que zero.")
                continue

            return valor

        except ValueError:
            print("Digite um valor numérico válido.")

def solicitar_data():
    while True:
        data = input("Data (AAAA-MM-DD): ")

        try:
            datetime.strptime(data, "%Y-%m-%d")
            return data

        except ValueError:
            print("Data inválida. Use o formato AAAA-MM-DD.")

def solicitar_categoria():
    categorias = listar_categorias()

    print("\n===== CATEGORIAS =====")

    for categoria_id, nome in categorias:
        print(f"{categoria_id}. {nome}")

    while True:
        try:
            categoria_id = int(input("Escolha o ID da categoria: "))

            for id_categoria, nome in categorias:
                if categoria_id == id_categoria:
                    return categoria_id

            print("Categoria inválida. Escolha uma das opções disponíveis.")

        except ValueError:
            print("Digite um número válido.")

def main():
    opcao = ""

    while opcao != "0":
        print("===== PERSONAL FINANCE MANAGER =====")
        print("1. Adicionar receita")
        print("2. Adicionar despesa")
        print("3. Listar transações")
        print("4. Consultar saldo")
        print("0. Sair")

        opcao = input ("Escolha uma opção:")

        if opcao == "1":
            descricao = input("Descrição da receita: ")
            valor = solicitar_valor()
            categoria_id = solicitar_categoria()
            data = solicitar_data()

       
            adicionar_transacao(
            descricao,
            valor,
            "receita",
            data,
            categoria_id
        )

            print("Receita adicionada:", descricao)
            print("Valor:", valor)
            print("Categoria:", categoria_id)
            print("Data:", data)

        elif opcao == "2":
            descricao = input("Descrição da despesa: ")
            valor = solicitar_valor()
            categoria_id = solicitar_categoria()
            data = solicitar_data()

            adicionar_transacao(
                descricao,
                valor,
                "despesa",
                data,
                categoria_id
            )

            print("Despesa adicionada:", descricao)
            print("Valor:", valor)
            print("Categoria:", categoria_id)
            print("Data:", data)

        elif opcao == "3":
            listar_transacoes()

        elif opcao == "4":
            saldo = consultar_saldo()

            print("Saldo:", saldo)

        elif opcao == "0":
            print("Encerrando o programa...")

        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
        