import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def linha(tam):
    print('-' * tam)