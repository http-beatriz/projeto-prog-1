# Sistema de Gestão de Supermercado - Mercearia Central

Este projeto é o resultado de muitas horas de café, desespero e revisões intensas de Programação 1. O objetivo foi transformar a teoria das fichas de atividades num sistema funcional com interface gráfica usando customtkinter, capaz de gerir uma mercearia sem rebentar com o terminal. 

Depois de tantas listas de exercícios, o código finalmente está rodando e pronto para a entrega (e eu estou pronta para as férias).

## Conceitos e Comandos Estruturais Usados

Para que o sistema não se tornasse um buraco negro de erros, apliquei os conceitos fundamentais da linguagem:

* print() e input(): A base da comunicação. O print() foi redirecionado para o painel de informações da interface gráfica para mostrar o que está acontecendo, enquanto o input() ainda pausa o programa no terminal para receber os dados do usuário (como o nome do cliente ou a opção do menu).
* int() e float(): Os salvadores contra os erros de tipo (TypeError). Usei int() para garantir que as quantidades do estoque são números inteiros e float() para que os preços e subtotais aceitem casas decimais, permitindo contas matemáticas exatas.
* Listas [] e Dicionários {}: A estrutura que segura o negócio. Cada produto ou funcionário é um dicionário com propriedades específicas (chave e valor, como {"produto": "Arroz", "preco": 5.50}). Esses dicionários são depois agrupados dentro de listas ordenadas para eu poder gerir o todo.
* Arquivos: A única forma de manter a sanidade e os dados salvos. Usei manipulação de arquivos de texto para guardar as informações no disco, garantindo que o estoque e o caixa não desapareçam magicamente sempre que o programa é fechado.

## Divisão dos Módulos e Vínculo com as Atividades de Revisão

O sistema foi estruturado de forma modular para organizar as responsabilidades de cada parte do código, aplicando os temas estudados ao longo do semestre:

* Módulo 0: Login e Equipe
  * Funções: fazer_login() e cadastrar_funcionario()
  * Origem: Lista de Estudos de Condicionais e Revisão do Teste 2
  * Aplicação: Utiliza estruturas condicionais (if/else) para validar as credenciais de acesso ao sistema e chaves de dicionários para armazenar e consultar os colaboradores da equipe de forma direta.

* Módulo 1: Estoque
  * Funções: listar_todos_produtos() e cadastrar_produto()
  * Origem: Lista de Exercícios de Dicionários e Estruturas de Repetição (For)
  * Aplicação: O estoque é gerido através de dicionários para agrupar as propriedades de cada item (nome, preço e quantidade). O laço "for" é utilizado para percorrer a lista de produtos e exibir o estoque atualizado no painel.

* Módulo 2: Vendas
  * Função: realizar_venda()
  * Aplicação: Executa a redução da quantidade de itens do estoque após a validação dos dados e calcula o valor final da compra realizada.

* Módulo 3: Relatórios
  * Funções: registrar_no_caixa() e exibir_fechamento_caixa()
  * Aplicação: Acumula o faturamento diário da mercearia e gera o relatório financeiro final detalhado por método de pagamento.

* Módulo 4: Fiado
  * Funções: registrar_fiado() e consultar_saldo_fiado()
  * Origem: Lista de Exercícios de Strings e Arquivos
  * Aplicação: Registra e consulta dívidas associadas a clientes. Utiliza funções de manipulação de strings para a limpeza de dados e escrita em arquivos de texto para garantir que as informações são salvas no disco.

## Como Executar o Sistema

Para rodar o projeto, é necessário instalar as dependências gráficas usadas no main.py. Execute os seguintes comandos no terminal:

pip install customtkinter
pip install Pillow

Depois, basta executar o arquivo principal:
python main.py