##################################################################################
# ARQUIVO MAIN - O CÉREBRO
##################################################################################


# -*- coding: utf-8 -*-
import sys
import customtkinter as ctk
from PIL import Image

# Importamos as funções de TODOS os módulos do seu sistema
from mod0_equipe import exibir_equipe, cadastrar_funcionario  
from mod1_estoque import listar_todos_produtos, cadastrar_produto  
from mod2_vendas import realizar_venda
from mod3_relatorio import registrar_no_caixa, exibir_fechamento_caixa
from mod4_fiado import registrar_fiado, consultar_saldo_fiado

# Configurações visuais do tema do CustomTkinter
ctk.set_default_color_theme("green")
ctk.set_appearance_mode('light')

# ---------------------------------------------------------
# CLASSE PARA REDIRECIONAR O PRINT PARA A TELA DA GUI
# ---------------------------------------------------------
class RedirecionadorTexto:
    def __init__(self, widget_texto):
        self.widget_texto = widget_texto

    def write(self, texto):
        # Ativa a caixa, insere o texto e desativa novamente para leitura
        self.widget_texto.configure(state="normal")
        self.widget_texto.insert("end", texto)
        self.widget_texto.see("end")  # Rola a barra de rolagem automaticamente
        self.widget_texto.configure(state="disabled")

    def flush(self):
        pass

# ---------------------------------------------------------
# JANELA PRINCIPAL DO SISTEMA
# ---------------------------------------------------------

class SistemaSupermercado(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Sistema de Gestão - Mercearia Preço Baixo")
        self.geometry("600x850") 

        # ---------------------------------------------------------
        # CABEÇALHO (Logo e Nome da Mercearia)
        # ---------------------------------------------------------

        self.imagem_logo = ctk.CTkImage(
            light_image=Image.open("logo.png"),
            dark_image=Image.open("logo.png"),
            size=(40, 40)
        )

        self.frame_cabecalho = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_cabecalho.pack(pady=15)

        self.label_logo = ctk.CTkLabel(self.frame_cabecalho, image=self.imagem_logo, text="")
        self.label_logo.pack(side="left", padx=10)

        self.label_titulo = ctk.CTkLabel(
            self.frame_cabecalho, 
            text="Mercearia Preço Baixo", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.label_titulo.pack(side="left")

        # ---------------------------------------------------------
        # BOTÕES DO MENU PRINCIPAL
        # ---------------------------------------------------------
        
        # Gestão de Equipe
        self.btn_equipe = ctk.CTkButton(
            self, text="👥 Gerenciar Equipe / Funcionários", command=self.acao_equipe, width=300, height=35
        )
        self.btn_equipe.pack(pady=5)

        # Cadastrar Produto
        self.btn_cad_produto = ctk.CTkButton(
            self, text="➕ Cadastrar Novo Produto", command=self.acao_cadastro_produto, width=300, height=35
        )
        self.btn_cad_produto.pack(pady=5)

        # Realizar Vendas
        self.btn_venda = ctk.CTkButton(
            self, text="🛒 Realizar Nova Venda", command=self.acao_venda, width=300, height=35
        )
        self.btn_venda.pack(pady=5)

        # Exibir Estoque (Utilizando a nova função)
        self.btn_estoque = ctk.CTkButton(
            self, text="📦 Exibir Estoque Atual", command=self.acao_estoque, width=300, height=35
        )
        self.btn_estoque.pack(pady=5)

        # Caixa / Relatórios
        self.btn_caixa = ctk.CTkButton(
            self, text="📊 Fechamento de Caixa", command=self.acao_caixa, width=300, height=35
        )
        self.btn_caixa.pack(pady=5)

        # Controle de Fiado
        self.btn_fiado = ctk.CTkButton(
            self, text="📖 Consultar Histórico de Fiado", command=self.acao_consulta_fiado, width=300, height=35
        )
        self.btn_fiado.pack(pady=5)

        # ---------------------------------------------------------
        # PAINEL DE INFORMAÇÕES (Visualizador Gráfico)
        # ---------------------------------------------------------

        self.label_console = ctk.CTkLabel(self, text="Painel de Informações:", font=ctk.CTkFont(size=14, weight="bold"))
        self.label_console.pack(pady=(15, 5))

        self.txt_console = ctk.CTkTextbox(self, width=500, height=250, font=ctk.CTkFont(family="Courier", size=12))
        self.txt_console.pack(pady=5)
        self.txt_console.configure(state="disabled")

        # Redireciona os comandos print() dos outros módulos para a nossa caixa de texto
        sys.stdout = RedirecionadorTexto(self.txt_console)

    def limpar_tela(self):
        """Limpa o painel gráfico antes de iniciar uma nova ação"""
        self.txt_console.configure(state="normal")
        self.txt_console.delete("1.0", "end")
        self.txt_console.configure(state="disabled")

    # ---------------------------------------------------------
    # FUNÇÕES DE AÇÃO DOS BOTÕES
    # ---------------------------------------------------------
    def acao_equipe(self):
        self.limpar_tela()
        print("--- GESTÃO DE EQUIPE ---")
        print("1 - Visualizar Funcionários")
        print("2 - Adicionar Novo Funcionário")
        opcao = input("Escolha uma opção no terminal: ").strip()
        
        if opcao == "1":
            self.limpar_tela()
            exibir_equipe()
        elif opcao == "2":
            cadastrar_funcionario()
        else:
            print("❌ Opção inválida.")

    def acao_cadastro_produto(self):
        self.limpar_tela()
        print("📝 Iniciando cadastro de produto no terminal...")
        cadastrar_produto()

    def acao_venda(self):
        self.limpar_tela()
        total, forma = realizar_venda()
        if total > 0:
            registrar_no_caixa(total, forma)
            if forma == "4":
                nome = input("Nome do Cliente: ")
                telefone = input("Telefone do Cliente: ")
                registrar_fiado(nome, telefone, total)

    def acao_estoque(self):
        self.limpar_tela()
        listar_todos_produtos() # Chamada atualizada com o novo nome da função

    def acao_caixa(self):
        self.limpar_tela()
        exibir_fechamento_caixa()

    def acao_consulta_fiado(self):
        self.limpar_tela()
        nome = input("Nome do Cliente para consulta: ")
        telefone = input("Telefone do Cliente para consulta: ")
        consultar_saldo_fiado(nome, telefone)

if __name__ == "__main__":
    app = SistemaSupermercado()
    app.mainloop()