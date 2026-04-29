# Bucles
# JECB

print("╔═══════════════╗")
print("╠   PROGRAMA 6  ╣")
print("╚═══════════════╝")
n = int(input("Introduce la altura del triángulo (entero positivo): "))
for i in range(n):
    for j in range(i+1):
        print("*", end="")
    print("")