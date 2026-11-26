import random
secreto = random.randint(1, 1000)

num = int(input("Dê o seu palpite:  "))
tentativas = 1
while num != secreto:
    tentativas += 1
    if num < secreto:
        print("O número secreto é maior")
    else:
        print("O número secreto é menor")
    num = int(input("Dê o seu palpite:  "))

print(f"Parabéns! Você acertou o número secreto {secreto} em {tentativas} tentativas.")
