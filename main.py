import random

elements = "+-/*!&$#?=@<>abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

comprimento = int(input("Digite o comprimeto da sua senha: "))

senha = ""

for i in range(comprimento):
    senha += random.choice(elements)

print(senha)