##################################################################################
# Módulo 0: Controle de Acesso e Equipe
##################################################################################

# Dicionário modelo
equipe = {
    "admin": "Admin@123",
    "vendedor1": "Vend@123"
}

def cadastrar_funcionario():
    print("\n--- CADASTRO DE NOVO FUNCIONÁRIO ---")

    continua = True
    while continua:
        novo_id = input("Digite o ID de usuário (ex: Beatriz): ").strip()

        if novo_id in equipe:
            print("ERRO: Esse ID de Usuário já está cadastrado. Tente Novamente")
        elif novo_id == "":
            print("ERRO: O ID não pode estar vazio.")
        else:
            continua = False 

    continua_senha = True
    while continua_senha:
        nova_senha = input("Digite sua senha: ")

        tamanho = False
        maiuscula = False
        minuscula = False
        digito = False
        especial = False
        consecutivo = False

        if len(nova_senha) >= 8:
            tamanho = True

        ultimo = ""
        contador = 1
        
        for letra in nova_senha:
            if letra == letra.upper() and letra not in "0123456789!@#$%&*":
                maiuscula = True
            if letra == letra.lower() and letra not in "0123456789!@#$%&*":
                minuscula = True
            if letra in "0123456789":
                digito = True
            if letra in "!@#$%&*":
                especial = True
            if letra == ultimo:
                contador += 1
            
            else:
                contador = 1
            ultimo = letra

        if contador >= 3:
            consecutivo = False
        
        # Verificando se alguma flag falhou
        if tamanho == False or maiuscula == False \
        or minuscula == False or digito == False \
        or especial == False or consecutivo == False:
            print("\n SECHA FRACA. Critérios não atendidos:")

            if tamanho == False:
                print(" - Ter pelo menos 8 caracteres")
            if maiuscula == False:
                print(" - Ter pelo menos uma letra maiúscula")
            if minuscula == False:
                print(" - Ter pelo menos uma letra minúscula")
            if digito == False:
                print(" - Ter pelo menos um dígito numérico")
            if especial == False:
                print(" - Ter pelo menos um caractere especial (!, @, #, $, %, &, *)")
            if consecutivo == False:
                print(" - Contém três caracteres consecutivos")
            print("Tente criar outra senha. \n")

        else:
            print("Senha forte aprovada!")
            continua_senha = False # Sai do laço se passar em tudo
        
        equipe[novo_id] = nova_senha
        print(f"Funcionário '{novo_id}' cadastrado com sucesso!")

##################################################################################

def fazer_login():
    print("\n --- LOGIN NO SISTEMA ---")
    usuario = input("ID de usuário: ").strip()
    senha = input("Senha: ")

    if usuario in equipe:
        if equipe[usuario] == senha:
            print(f"Acesso liberado! Bem-vindo(a), {usuario}")
            return True
        else:
            print("Erro: Senha incorreta.")
    else:
        print("Erro: Usuário não encontrado.")
    return False
    
##################################################################################

def exibir_equipe():
    print("--- LISTA DE FUNCIONÁRIOS ---")
    if len(equipe) == 0:
        print("Nenhum funcionário cadastrado.")
        return
        
    # Loop manual simples pelas chaves do dicionário
    for usuario in equipe:
        print(f"- Usuário: {usuario}")