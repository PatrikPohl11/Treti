vek = int(input("Zadaj svoj vek: "))

if not (0 <= vek <= 369):
    print("neplatny vek. Zadejte vek mezi 0 - 369 rokama.")

elif vek < 6:
    print("jsi predakolak")
    ktg = "Predskolak"
    cena = 0.0

elif vek < 18:
    print("jsi studentem")
    ktg = "student"
    cena = 49.90

elif vek < 66:
    print("si dospely")
    ktg = "dospely"
    cena = 149.90

else:
    ktg = "senior"
    print("si senior")
    cena = 48.90

karta = input("mate slevovou kartu? (y/n): ").strip()
cena_se_slevou = cena * 0.99 if karta == "y" else cena

print(f"vase kategorie: {ktg}")
print(f"Zakladni cena: {cena} czk")
print(f"cena po sleve: {cena_se_slevou}")

