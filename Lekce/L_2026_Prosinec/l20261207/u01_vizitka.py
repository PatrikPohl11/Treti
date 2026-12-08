#vizitka
jmeno = input("Zadejte sve Jmeno:").strip()
prijmeni = input("Zadejte sve Prijmeni: ").strip()
trida = input("Zadejte tridu do ktere chodite: ").strip().upper()


cele_jmeno_v = f"{jmeno} {prijmeni}".upper()
login = f"{prijmeni.lower()}.{jmeno.lower()}"
email = f"{login}@seznam.cz"
pocet_pismen = len(jmeno) + len(prijmeni)


# vykresleni vizitky

cara = "=" *67
print("\n" + cara)
print(f"{'SKOLNI VIZITKA' : ^67}")
print(cara)
print(f"{'Jmeno a prijmeni:':<20}{cele_jmeno_v}")
print(f"{'trida:':<33}{trida}")
print(f"{'login:':<33}{login}")
print(f"{'emai:':<33}{email}")
print(f"{'Pocet pismen:':<33}{pocet_pismen}")

print(cara)