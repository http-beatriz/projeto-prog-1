##################################################################################
# Módulo 3: Fechamento de Caixa e Relatórios
##################################################################################

# Dicionário global para acumular o caixa do dia
caixa_do_dia = {
    "faturamento_total": 0.0,
    "qtd_vendas": 0,
    "por_forma_pagamento": {
        "1": 0.0,  # Pix
        "2": 0.0,  # Dinheiro
        "3": 0.0,  # Cartão
        "4": 0.0   # Fiado
    }
}

def registrar_no_caixa(valor_venda, forma_pagamento):

    # Acumula os valores de cada venda realizada no caixa do dia
    if valor_venda > 0:

        # Acumuladores tradicionais das suas listas
        caixa_do_dia["faturamento_total"] = caixa_do_dia["faturamento_total"] + valor_venda
        caixa_do_dia["qtd_vendas"] = caixa_do_dia["qtd_vendas"] + 1
        
        # Acumula o valor na forma de pagamento específica se ela for válida
        if forma_pagamento in caixa_do_dia["por_forma_pagamento"]:
            total_anterior = caixa_do_dia["por_forma_pagamento"][forma_pagamento]
            caixa_do_dia["por_forma_pagamento"][forma_pagamento] = total_anterior + valor_venda


def exibir_fechamento_caixa():
    print("\n=========================================")
    print("FECHAMENTO DE CAIXA DIÁRIO")
    print("=========================================")
    
    print(f"Total de Vendas Realizadas: {caixa_do_dia['qtd_vendas']}")
    print(f"Faturamento Total: R$ {caixa_do_dia['faturamento_total']:.2f}")
    print("-----------------------------------------")
    print("Detalhamento por Forma de Pagamento:")
    
    # Mapeamento para exibir os nomes bonitos na tela
    nomes_formas = {
        "1": "PIX",
        "2": "DINHEIRO",
        "3": "CARTÃO",
        "4": "FIADO"
    }
    
    # Laço .items() para percorrer o dicionário
    for codigo, valor in caixa_do_dia["por_forma_pagamento"].items():
        nome_da_forma = nomes_formas[codigo]
        print(f"- {nome_da_forma}: R$ {valor:.2f}")
    print("=========================================")