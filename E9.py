# Bucles
# JECB

print("╔═══════════════╗")
print("╠   PROGRAMA 9  ╣")
print("╚═══════════════╝")

import pyfiglet

titulo = pyfiglet.figlet_format("Jefferson")
print(titulo)

key = "contraseña"
password =""
while password != key:
    password = input("Introduce la contraseña: ")
print("Contraseña correcta")