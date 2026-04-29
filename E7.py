# Bucles
# JECB

import pyfiglet

titulo = pyfiglet.figlet_format("Jefferson")
print(titulo)

print("╔═══════════════╗")
print("╠   PROGRAMA 7  ╣")
print("╚═══════════════╝")

for i in range(1, 11):
    for j in range(1, 11):
        print(i*j, end="\t")
    print("")