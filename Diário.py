evento = input("O que aconteceu hoje na missão?")

with open("Diario.txt", "a") as arquivo:
    arquivo.write(f"- {evento}\n")

print("Registro no diário de bordo!")
