def jogar():
    print("*********************************")
    print("*** Bem-vindo ao jogo da Forca! ***")
    print("*********************************\n")

    palavra_secreta = "banana"
    letras_acertadas = ["_" for letra in palavra_secreta]

    enforcou = False
    acertou = False
    erros = 0
    max_erros = 6

    print("A palavra tem {} letras.".format(len(palavra_secreta)))
    print(" ".join(letras_acertadas))

    while not acertou and not enforcou:
        chute = input("Digite uma letra: ").lower().strip()

        if chute in palavra_secreta:
            print(f"Boa! A letra '{chute}' está na palavra.")
            for i, letra in enumerate(palavra_secreta):
                if letra == chute:
                    letras_acertadas[i] = letra
        else:
            erros += 1
            print(f"Ops! A letra '{chute}' não está na palavra. Erros: {erros}/{max_erros}")

        print(" ".join(letras_acertadas))

        enforcou = erros >= max_erros
        acertou = "_" not in letras_acertadas

    if acertou:
        print("\nParabéns! Você acertou a palavra '{}'!".format(palavra_secreta))
    else:
        print("\nQue pena! Você foi enforcado! A palavra era '{}'.".format(palavra_secreta))

    print("Fim do jogo")


if __name__ == "__main__":
    jogar()