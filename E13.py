# Bucles
# JECB

import pyfiglet

titulo = pyfiglet.figlet_format("Jefferson")
print(titulo)

print("╔════════════════╗")
print("╠   PROGRAMA 13  ╣")
print("╚════════════════╝")

while True:
    frase = input("Introduce algo: ")
    if frase == "salir":
        break
    print(frase)