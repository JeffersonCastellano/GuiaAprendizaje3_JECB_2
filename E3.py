# Bucles
# JECB

import pyfiglet

titulo = pyfiglet.figlet_format("Jefferson")
print(titulo)

print("╔═══════════════╗")
print("╠   PROGRAMA 3  ╣")
print("╚═══════════════╝")

n = int(input("Introduce un número entero positivo: "))
for i in range(1, n+1, 2):
     print(i, end=", ")