from random import randint
from time import sleep
from settings import (
    TENTATIVAS,
    LARGURA,
    VERM,
    VERDE,
    AMARELO,
    RESET,
    MIN_NUM,
    MAX_NUM
)


def jogar():
    acertou = False
    tentativas = TENTATIVAS
    score = 0
    comp = randint(MIN_NUM, MAX_NUM)

    # print(comp)  # debug

    print('-' * LARGURA)
    print(
        f'Tente adivinhar o {AMARELO}NÚMERO{RESET} {VERDE}SECRETO!{RESET}\n'
        f'   !!! Você tem {VERM}{TENTATIVAS} TENTATIVAS{RESET} !!!'
    )
    print('-' * LARGURA)

    while tentativas > 0:
        sleep(1)
        print('-' * LARGURA)
        print('❓ QUAL O NÚMERO SECRETO ❓'.center(32))
        print('-' * LARGURA)
        sleep(.6)

        tentativas -= 1
        score += 1

        while True:
            try:
                num = int(input("Digite seu palpite: "))
                if MIN_NUM <= num <= MAX_NUM:
                    break
                else:
                    print(
                        f'{AMARELO}⚠ Digite um número entre {MIN_NUM} e {MAX_NUM}!{RESET}')
            except ValueError:
                print(f'{VERM}❌ Digite apenas números!{RESET}')

        print()
        print(f'{VERM}VOCÊ TEM {tentativas} TENTATIVAS...{RESET}'.center(42))

        distancia = abs(comp - num)

        if distancia == 0:
            acertou = True
            break
        elif distancia <= 2:
            print(f'{VERDE}🔥 MUITO PERTO!{RESET}')
        elif distancia <= 5:
            print(f'{AMARELO}😐 PERTO...{RESET}')
        else:
            print(f'{VERM}🥶 LONGE!{RESET}')

        if comp > num:
            print('-' * LARGURA)
            print(
                f'O número que escolhi é {VERM}↑{RESET} que {AMARELO}{num}{RESET}!')
        else:
            print('-' * LARGURA)
            print(
                f'O número que escolhi é {VERM}↓{RESET} que {AMARELO}{num}{RESET}!')

    return acertou, score, comp, num
