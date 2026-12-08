import random 

moznost = ["kamen", "nuzky", "papir"]
vyhry = 0
vyhry_bot = 0

while True:

    opakovani_origo = int(input("Zadejte pocet opakovani: "))           #pro spravny vypocet celkové vyhry/prohry (mezi vsemi kolami)
    opakovani = opakovani_origo                 # odtud se nasledne odecita po kazdem kole - kdyz dojne na 0 - hra se ukonci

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
        vyhry, vyhry_bot = vyhry + 1, vyhry_bot + 1

    # vsechny prohry
    elif bot == "kamen" and clovek == "nuzky":
        print("Prohra :(")
        vyhry_bot = vyhry_bot + 1
    elif bot == "papir" and clovek == "kamen":
        print("Prohra :(")
        vyhry_bot = vyhry_bot + 1
    elif bot == "nuzky" and clovek == "papir":
        print("Prohra :(")
        vyhry_bot = vyhry_bot + 1
        
    else:
        print("Vyhra!!")
        vyhry = vyhry + 1

    opakovani = opakovani - 1                       # odecte 1 z mnoziny opakovani po dojeti kazdeho kola

#zakonceni
    if opakovani == 0:
        print("konec")
        if vyhry > vyhry_bot:
            print("Gratulace, porazil jsi bota!")
            print("Vyhral jsi: ", vyhry,"x z ", opakovani_origo, "pokusu")
        elif vyhry == vyhry_bot:
            print("Remiza!")
            print("Vyhral jsi: ", vyhry,"x z ", opakovani_origo, "pokusu")
        else:
            print("Bot je lepsi")
            print("Vyhral jsi: ", vyhry,"x z ", opakovani_origo, "pokusu")
        break
    else:
        print("Zbyva ti ", opakovani, " pokusu")
        print("Vyhral jsi: ", vyhry,"x")    