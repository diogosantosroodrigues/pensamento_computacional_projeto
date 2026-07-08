'''
Projeto Hamburgueria / Açaiteria

PO (Product Owner):
Como dona do projeto, quero um sistema para controlar pedidos e vendas.

QA:
Como compradora, quero um sistema rápido e eficiente para pedir meus produtos.

TECH:
Como programadora, quero um sistema organizado e de fácil acesso.

DEV:
Como desenvolvedora, quero implementar novas funcionalidades.

UX:
Como designer de experiência do usuário, quero uma interface amigável.

IA:
Como analista de dados, quero coletar informações de vendas para analisar
padrões de consumo e melhorar o negócio.
'''

# Lista para guardar os produtos cadastrados
produtos = []


while True:

    print('\n------------------------------------------------')
    print('Bem-vindo ao sistema de vendas - Hamburgueria!')
    print('------------------------------------------------')

    print('1 - Cadastrar produto')
    print('2 - Listar produtos')
    print('3 - Realizar venda')
    print('4 - Sair')
    print('5 - Carrinho')
    print('6 - Endereço')
    print('7 - remover produto')
    print('8 - atualizar estoque')
    print('9 - enviado para entrega')


     


     
    print('------------------------------------------------')

    opcao = input('Digite a opção desejada: ')


    # Cadastrar produto
    if opcao == '1':

        print('\nCadastro de produto')

        nome_produto = input('Digite o nome do produto: ')
        quantidade_estoque = int(input('Digite a quantidade em estoque: '))
        preco_produto = float(input('Digite o preço do produto: '))
        validade_produto = input('Digite a validade do produto: ')
        descricao_produto = input('Digite a descrição do produto: ')


        produto = {
            'nome': nome_produto,
            'quantidade': quantidade_estoque,
            'preco': preco_produto,
            'validade': validade_produto,
            'descricao': descricao_produto
        }


        produtos.append(produto)

        print('\nProduto cadastrado com sucesso!')


    # Listar produtos
    elif opcao == '2':

        print('\nListando produtos...')

        if len(produtos) == 0:
            print('Nenhum produto cadastrado no sistema ainda.')

        else:
            for produto in produtos:

                print('\n-----------------------------')
                print('Produto:', produto['nome'])
                print('Quantidade:', produto['quantidade'])
                print('Preço: R$', produto['preco'])
                print('Validade:', produto['validade'])
                print('Descrição:', produto['descricao'])


    # Realizar venda
    elif opcao == '3':

        print('\nRealizando venda...')

        nome_venda = input('Digite o nome do produto vendido: ')

        produto_encontrado = False


        for produto in produtos:

            if produto['nome'] == nome_venda:

                produto_encontrado = True


                if produto['quantidade'] > 0:

                    produto['quantidade'] -= 1

                    print('Venda realizada com sucesso!')

                else:

                    print('Produto sem estoque.')


        if produto_encontrado == False:

            print('Produto não encontrado.')


    # Sair do sistema
    elif opcao == '0':

        print('Sistema encerrado.')
        break


    else:

        print('Opção inválida. Digite novamente.')
