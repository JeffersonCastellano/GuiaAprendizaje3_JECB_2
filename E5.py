# Bucles
# JECB

print("╔═══════════════╗")
print("╠   PROGRAMA 5  ╣")
print("╚═══════════════╝")

amount = float(input("¿Cantidad a invertir? "))
interest = float(input("¿Interés porcentual anual? "))
years = int(input("¿Años?"))
for i in range(years):
    amount *= 1 + interest / 100
    print("Capital tras " + str(i+1) + " años: " + str(round(amount, 2)))