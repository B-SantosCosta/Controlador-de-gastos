#%%
def criar_gasto():
    data = input("Digite a data do gasto (dd/mm/aaaa): ")
    categoria = input("Digite a categoria do gasto: ")
    descricao = input("Digite a descrição do gasto: ")
    valor = float(input("Digite o valor do gasto: "))
    novo_gasto = {
        "data": data,
        "categoria": categoria,
        "descricao": descricao,
        "valor": valor
       
    }
    return novo_gasto


#%%

gastos = []

while True:
    print("1. Adicionar gasto")
    print("2. Listar gastos")
    print("3. Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        gasto = criar_gasto()
        gastos.append(gasto)
        print("Gasto adicionado com sucesso!")
    elif opcao == "2":
        print("\n=== GASTOS REGISTRADOS ===")

        for gasto in gastos:
            print(
            f"{gasto['data']} | "
            f"{gasto['categoria']} | "
            f"{gasto['descricao']} | "
            f"R$ {gasto['valor']:.2f}"
        )
    elif opcao == "3":
        break
    else:
        print("Opção inválida. Tente novamente.")


gastos
# %%
