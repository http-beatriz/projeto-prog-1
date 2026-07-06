##################################################################################
# Módulo 4: Controle de Fiado (Vendas a Prazo)
##################################################################################

def registrar_fiado(nome_cliente, telefone, valor_venda):
    # Grava uma nova dívida no arquivo do cliente usando o modo 'a'
    
    # Criando o nome do arquivo juntando o nome e o telefone (tudo em minúsculo e sem espaços)
    nome_limpo = nome_cliente.strip().lower().replace(" ", "_")
    arquivo_cliente = f"fiado_{nome_limpo}_{telefone}.txt"
    
    # Usar append pra manter as informações anteriores
    with open(arquivo_cliente, "a") as n_a:
        n_a.write(f"Venda: R$ {valor_venda:.2f}\n")
    
    print(f"Valor de R$ {valor_venda:.2f} registrado na conta de {nome_cliente}!")


def consultar_saldo_fiado(nome_cliente, telefone):
    
    # Lê o arquivo do cliente e mostra o histórico de dívidas
    nome_limpo = nome_cliente.strip().lower().replace(" ", "_")
    arquivo_cliente = f"fiado_{nome_limpo}_{telefone}.txt"
    
    print(f"\n HISTÓRICO: {nome_cliente}")
    print("-----------------------------------------")
    
    # Usar try/except para o caso de o cliente não ter nenhum arquivo criado ainda
    try:
        with open(arquivo_cliente, "r") as n_a:
            linhas = n_a.readlines()
            for linha in linhas:
                print(f"- {linha.strip()}")
    except FileNotFoundError:
        print("Nenhuma dívida encontrada para este cliente.")
    
    print("=========================================")