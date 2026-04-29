# Bucles
# JECB

import pyfiglet

titulo = pyfiglet.figlet_format("Jefferson")
print(titulo)

print("╔═══════════════╗")
print("╠   PROGRAMA 4  ╣")
print("╚═══════════════╝")

n = int(input("Introduce un número entero positivo: "))
for i in range(n, -1, -1):
    print(i, end=", ")