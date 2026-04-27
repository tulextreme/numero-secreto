from game import jogar
from settings import (
    TENTATIVAS,
    LARGURA,
    VERM,
    VERDE,
    AMARELO,
    RESET
)
import os

os.system('cls' if os.name == 'nt' else 'clear')

while True:
    acertou, score, comp, num = jogar()

    if not acertou:
        print('-' * LARGURA)
        print(f'{VERM}Acabou suas chances!{RESET}'.center(41))
        print('-' * LARGURA)
        print(f'{VERM}💀💀💀 =GAME OVER= 💀💀💀{RESET}'.center(38))
        print('-' * LARGURA)
    else:
        print('-' * LARGURA)

        if score == 1:
            print(f'🏆🏆🏆>>> {AMARELO}ARRASOU{RESET} <<<🏆🏆🏆'.center(37))
        else:
            print(f'{AMARELO}🏆 >>> ACERTOU <<< 🏆{RESET}'.center(39))

        print('-' * LARGURA)
        print(f'Você escolheu {VERDE}{num}{RESET}, e eu escolhi {VERDE}{comp}{RESET}')
        print(f'Você acertou em {VERDE}{score}{RESET} {AMARELO}tentativas!{RESET}')
        print('-' * LARGURA)

    resp = input(f'{AMARELO}Quer jogar novamente? [S/N]: {RESET}').strip().upper()

    if resp != 'S':
        print('-' * LARGURA)
        print(f'{VERDE}🫷😁🫸 OBRIGADO POR JOGAR!🫷😁🫸{RESET}'.center(40))
        print('-' * LARGURA)
        break

    os.system('cls' if os.name == 'nt' else 'clear')