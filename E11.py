# Bucles
# JECB

import pyfiglet

titulo = pyfiglet.figlet_format("Jefferson")
print(titulo)

print("╔════════════════╗")
print("╠   PROGRAMA 11  ╣")
print("╚════════════════╝")

word = input("Introduce una palabra: ")
for i in range(len(word)-1, -1, -1):
    print(word[i])