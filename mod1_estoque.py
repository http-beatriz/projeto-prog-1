
##################################################################################
# Módulo 1: Controle de Estoque
##################################################################################

# Estoque inicial configurado diretamente com números (int e float)
estoque = {
    "000": {
        "produto": "Arroz",
        "marca": "Pop",
        "quantidade": 10,
        "quantidade_minima": 3,
        "preco": 5.00
    }
}

##################################################################################

def cadastrar_produto():
    print("\n --- CADASTRO DE NOVO PRODUTO ---")

    continua = True
    while continua:
        novo_codigo = input("Digite o código/ID único para o produto (ex: 001): ").strip()
        
        if novo_codigo in estoque:
            print("ERRO: Esse código já está associado a outro produto.")
        elif novo_codigo == "":
            print("ERRO: O código não pode estar vazio.")
        else:
            continua = False

    produto = input("Nome do produto (ex: Arroz 1kg): ").strip()
    marca = input("Marca do produto (ex: Pop): ").strip()
    quantidade = int(input("Quantidade inicial do produto no estoque: "))
    quantidade_minima = int(input("Quantidade mínima para reposição: "))
    preco = float(input("Preço de venda (R$): "))

    dados_produto = {}
    dados_produto["produto"] = produto
    dados_produto["marca"] = marca
    dados_produto["quantidade"] = quantidade
    dados_produto["quantidade_minima"] = quantidade_minima
    dados_produto["preco"] = preco

    estoque[novo_codigo] = dados_produto
    print(f"Produto '{produto}' da marca '{marca}' foi cadastrado com sucesso!")

##################################################################################

def consultar_produto():
    print("\n --- CONSULTA DE PRODUTO ---")
    codigo = input("Digite o código do produto que deseja consultar: ")

    if codigo in estoque:
        produto = estoque[codigo]
        print("\n Informações do produto:")
        print(f"- Produto: {produto['produto']}")
        print(f"- Marca: {produto['marca']}")
        print(f"- Quantidade Atual: {produto['quantidade']} unidades")
        print(f"- Quantidade Mínima: {produto['quantidade_minima']} unidades")
        print(f"- Preço: R$ {produto['preco']:.2f}")
    else: 
        print("\n Código inválido ou produto não encontrado")
        listar_todos_produtos()

##################################################################################

def listar_todos_produtos():
    print("\n --- PRODUTOS DISPONÍVEIS NO ESTOQUE ---")
    print("Código - Produto - Marca - Qtd")
    print("-" * 40)
    for codigo in estoque:
        produto = estoque[codigo]
        print(f"{codigo} - {produto['produto']} - {produto['marca']} ({produto['quantidade']} un)")
    print("-" * 40)

##################################################################################