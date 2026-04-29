# Bucles
# JECB

import pyfiglet

titulo = pyfiglet.figlet_format("Jefferson")
print(titulo)

print("╔═══════════════╗")
print("╠   PROGRAMA 2  ╣")
print("╚═══════════════╝")

age = int(input("¿Cuántos años tienes? "))
for i in range(age):
    print("Has cumplido " + str(i+1) + " años")