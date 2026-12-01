print("=============== Nakupni seznam V2 ===============")
seznam = []                                                                 #prazdny nakupni seznam


def prid_pol():
    while True:                                                                 #opakuje furt dokad nezadas "end"
        polozka = (input("Zadej co chces koupit: (Pro konec napis end)")).lower()
        seznam.append(polozka)

        if polozka == "end":
            break
    seznam.remove("end")                                                            #odstarni polozku "end" ze seznamu

prid_pol()

print("=======================================================")

while True:                                                                       #kdyz je seznam prazdny (kdyz se zada pouze end) spusti se tohle: program se zapta jestli ho chces ukoncit nebo znova zadat polozky
    if not seznam:                                                             
        print("seznam je prazdny, chces program opustit(1) nebo pridat polozky(2)?")
    else:
        break

    while True:
        moznost = input("Vyber moznost 1 - konec | 2 - pridat polozky:")
        vyb = ["1", "2"]
        if moznost in vyb:
                break
        print("Zadal si spatnou moznost")
    
    if moznost == "2":
        prid_pol()
    else:
        print("Program ukoncen")
        exit()


print(f"Potrebujes koupit: {seznam}")