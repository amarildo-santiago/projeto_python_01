import os

restaurantes = [{'nome':'Son Sushi', 'categoria':'Japonesa', 'status': False}, 
                {'nome':'Mais Sabor', 'categoria':'Mineira', 'status': False},
                {'nome':'Fornao', 'categoria':'Pizzaria', 'status': False}]

print('''
      █▀ ▄▀█ █▄▄ █▀█ █▀█   █▀▀ ▀▄▀ █▀█ █▀█ █▀▀ █▀ █▀
      ▄█ █▀█ █▄█ █▄█ █▀▄   ██▄ █░█ █▀▀ █▀▄ ██▄ ▄█ ▄█
      ''')

def exibir_opcoes():
      print('\n1. Cadastrar Restaurantes')
      print('2. Listar Restaurantes')
      print('3. Alterar Status do Restaurante')
      print('4. Sair')

def subtitulo(mensagem):
     asteriscos = '*' * (len(mensagem))
     print(f'\n{asteriscos}')
     print(mensagem)
     print(asteriscos)

def limpar_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')
 
def encerrar_app():
     print('\nPrograma encerrado!')

def retornar_ao_menu():
      input('\nDigite qualquer tecla para voltar ao menu principal: ')
      main()

def opcao_invalida():
     print('Opção inválida!\n')
     retornar_ao_menu()

def cadastrar_restaurante():
     subtitulo('Cadastre o seu restaurante')
     nome_restaurante = input('\nDigite o nome do restaurante que deseja cadastrar: ')
     categoria_restaurante = input('\nAgora digite o nome da Categoria: ')
     dados_do_restaurante = {'nome': nome_restaurante, 'categoria': categoria_restaurante, 'status': False}
     restaurantes.append(dados_do_restaurante)
     print('\nRestaurante cadastrado com sucesso!')
     retornar_ao_menu()

def listar_restaurantes():
     subtitulo('Listagem de restaurantes')
     print('\nRestaurantes cadastrados:\n')
     for restaurante in restaurantes:
          nome_restaurante = restaurante['nome']
          categoria_restaurante = restaurante['categoria']
          stutus_restaurante = 'Ativado' if restaurante['status'] else 'Desativado'
          print(f'-> {nome_restaurante.ljust(22)} | {categoria_restaurante.ljust(20)} | {stutus_restaurante.ljust(20)}')
     retornar_ao_menu() 

def alterar_status():
     subtitulo('Altere o Status do Restaurante!')
     nome_entrada = input('\nDigite o nome do restaurante que deseja Alterar: ')
     status_busca = False
     for i in restaurantes:
            if nome_entrada ==  i['nome']:
                  i['status'] = not i['status']
                  print('\nStatus Alterado com sucesso!') 
                  status_busca = True
     if not status_busca:
          print('\nNão encontramos nenhum restaurante com esse nome!')
     retornar_ao_menu()
          
          

def escolher_opcao():
      try:
            opcao_escolhida = int(input('\nEscolha uma opção: '))

            if opcao_escolhida == 1:
                  cadastrar_restaurante()
            elif opcao_escolhida == 2:
                  listar_restaurantes()
            elif opcao_escolhida == 3:
                  alterar_status()
            elif opcao_escolhida == 4:
                  encerrar_app()
            else:
                  opcao_invalida()
      except:
           opcao_invalida()

def main():
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()