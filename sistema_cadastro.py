produtos = [] # Chamamos uma variável produto que recebe uma lista vázia 
continuar = True # Chamamos uma variável continuar que recebe True

# Função -> Método valor_total_produto, onde ocorre dois parâmentros (quantidade e preço)
def valor_total_produto(quantidade, preco):
    
    return quantidade * preco 

# While | for -> Estrutura de repetição 
# Enquanto continuar for igual a True o sistema vai continuar 
while continuar:
    
    print("======= Cadastrar Produto +++++++")
    print("1 - Cadastrar Produto")
    print("2 - Listar Produto")
    print("3 - Sair")
    
    # Escolher é uma variável onde você seleciona uma das opções do sistemas cadastrar produto 
    # Estamos usando o dado int 
    escolher = int (input("Escolhar uma opção:"))
    
    #
    # if | elif | else -> Estrutura condicional 
    # se escolher for igual a 1 -> Será mostrado a parte de (cadastrar produto)
    if escolher == 1:
        
        # Variável qtd_produto -> O usuário selecionará quantos produtos serão cadastrados 
        qtd_Produto = int(input("Quantos produtos serão cadastrados:"))
        
        # A variável qtd_produtos será numerada 
        # Para isso ocorrer, devemos chamar uma variável vazia -> i
        # i = 0
        # Função -> range -> Responsável por gerar a seuquência de números  
        for i in range(qtd_Produto):
            
            # Neste momento iremos forçar a variável i, NÃO SERÁ MAIS 0 - Começará 
            print(f"======== PRODUTO {i + 1 } ========")
            nome = str(input("Qual o nome do produto:"))
            preco = float(input("Qual e o preço:"))
            quantidade = int(input("Qual a quantidade:"))
            print("+++++++++++++++++++++++++++++++++++++++")
            
            # Variável valor_total -> recebe o método, selecionando as 2 variáveis anteriores  
            valor_total = valor_total_produto(quantidade, preco)
            # Variável produto, onde recebe a função biblioteca
            # Essa biblioteca segue os nomes das variáveis que foram criadas antes 
            produto = {
                "nome": nome,
                "preco": preco,
                "quantidade": quantidade,
                "valor_total": valor_total
            }
            # Variável produtos onde recebe uma lista vazia
            # Essa lista vazia adicionará uma nova variável, dentro dela -> 
            produtos.append(produto)
    
    
    elif escolher == 2:
        #se a quantidade de produtos for igual a , mostrará (nenhum produto cadastrado)
        # Se tamanho dos produtos for igual a 0
        # Len -> serve para retornar o número de itens 
        if len(produtos) == 0:
            
            print("Nenhum produto cadastrado")
        
        # Para cada produ em cada produtos
        for produ in produtos:
            
            # Cada produto cadastrado, vai mostrar esses 4 prints 
            # Para cada produto
            print("🦄👾🐈‍⬛🦑🪼🩻🪻------------------------🤠")
            print("nome", produ["nome"])
            print("preço", produ["preco"])
            print("quantidade", produ["quantidade"])
            print(f"valor total {produ["valor_total"]:.2f}")
    
    elif escolher == 3:
        
        # Chamamos novamente a variável continuar, que desta vez irá receber 
        # False, indicando que o programa vai parar.
        continuar = False
        print("O Programa foi encerrado")

    else:
        print("Opção Inválida")        
