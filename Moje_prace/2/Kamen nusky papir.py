# Verze 2

import random 

moznost = ["kamen", "nuzky", "papir"]

while True:

    opakovani = int(input("Zadejte pocet opakovani: "))

    if opakovani > 0:
        break
    print("!! Minimalni pocet opakovani je 1 !! ")

while opakovani > 0:
    bot = random.choice(moznost).lower()
    while True:
        clovek = input("Zadej co chces pouzit (Kamen, Nuzky, Papir): ").lower()

        if clovek in moznost:
            break
        print("Zadal si gupotu, pis poradne!")

    print("========================================")

    print("bot zvolil: ",bot)
    print("clovek zvolil: ", clovek)

    print("========================================")

    if bot == clovek:
        print("Remiza!")

    # vsechny prohry
    elif bot == "kamen" and clovek == "nuzky":
        print("Prohra :(")
    elif bot == "papir" and clovek == "kamen":
        print("Prohra :(")
    elif bot == "nuzky" and clovek == "papir":
        print("Prohra :(")
        
    else:
        print("Vyhra!!")

    opakovani = opakovani - 1

    if opakovani == 0:
        print("konec")
        break
    else:
        print("Zbyva ti ", opakovani, " pokusu")
    