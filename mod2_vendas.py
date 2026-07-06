##################################################################################
# Módulo 2: Fluxo de Vendas e Sistema de Busca
##################################################################################

from mod1_estoque import estoque

def realizar_venda():
    print("\n=========================================")
    print("--- INICIANDO NOVA VENDA ---")
    print("=========================================")

    total_venda = 0
    quantidade_itens = 0
    carrinho = []

    continua_venda = True
    while continua_venda:
        busca = input("\nDigite o nome do produto (ou ENTER para fechar): ").strip()

        if busca == "":
            continua_venda = False
            continue

        produtos_encontrados = []
        for codigo in estoque:
            produto = estoque[codigo]
            if busca.lower() in produto['produto'].lower():
                produtos_encontrados.append((codigo, produto))
        
        if len(produtos_encontrados) == 0:
            print("Nenhum produto encontrado com esse nome. Tente novamente.")
            continue

        print("\n RESULTADOS ENCONTRADOS:")
        for i in range(len(produtos_encontrados)):
            prod = produtos_encontrados[i][1]
            print(f"[{i + 1}] {prod['produto']} (Marca: {prod['marca']}) - R$ {prod['preco']:.2f}")

        opcao = int(input("\nEscolha o número da opção desejada: "))
        indice_ajustado = opcao - 1

        if indice_ajustado >= 0 and indice_ajustado < len(produtos_encontrados):
            codigo_escolhido, dados_produto = produtos_encontrados[indice_ajustado]
            qtd_desejada = int(input(f"Quantidade de '{dados_produto['produto']}': "))

            if qtd_desejada <= dados_produto["quantidade"]:
                subtotal = dados_produto["preco"] * qtd_desejada
                
                # CORREÇÃO: Subtração numérica básica e direta da quantidade
                dados_produto["quantidade"] = dados_produto["quantidade"] - qtd_desejada
                
                total_venda = total_venda + subtotal
                quantidade_itens = quantidade_itens + qtd_desejada
                
                carrinho.append(f"[{codigo_escolhido}] {dados_produto['produto']} * {qtd_desejada} - R$ {subtotal:.2f}")
                print(f"{dados_produto['produto']} adicionado ao carrinho!")
            else:
                print(f"Estoque insuficiente! Disponível: {dados_produto['quantidade']}")
        else:
            print("Opção inválida!")

    if quantidade_itens > 0:
        print("\n=========================================")
        print("RESUMO DO CUPOM FISCAL")
        print("=========================================")
        for item in carrinho:
            print(item)
        print("-----------------------------------------")
        print(f"TOTAL DE ITENS: {quantidade_itens}")
        print(f"TOTAL A PAGAR: R$ {total_venda:.2f}")
        print("=========================================")
        
        print("\nFormas de pagamento:")
        print("1 - PIX\n2 - DINHEIRO\n3 - CARTÃO\n4 - FIADO")
        forma_pagamento = input("Escolha como quer prosseguir: ").strip()
        
        return total_venda, forma_pagamento
    else:
        print("\nVENDA CANCELADA. Nenhum item foi registrado.")
        return 0, ""
    
##################################################################################