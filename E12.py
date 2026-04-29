# Bucles
# JECB

import pyfiglet

titulo = pyfiglet.figlet_format("Jefferson")
print(titulo)

print("╔════════════════╗")
print("╠   PROGRAMA 12  ╣")
print("╚════════════════╝")

frase = input("Introduce una frase: ")
letra = input("Introduce una letra:")
contador = 0
for i in frase:
    if i == letra:
        contador += 1
print("La letra '%s' aparece %2i veces en la frase '%s'." % (letra, contador, frase))