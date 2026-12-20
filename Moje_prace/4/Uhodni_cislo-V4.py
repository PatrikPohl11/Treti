import random

od = int(input("zadej od kolika budes hadat: "))                                        #zadas spodni hranici hadani
while True:
    do = int(input("zadej do kolika chces hadat: "))                                    #zadas vrchni hranici hadani
    if do <= od:                                                                        #ochrana proti zadani nizsiho(nebo stejneho) cisla jak v predchozim kroku - musis zadat vyssi jinak te to nepusti
        print("Vrchni hranice hadani musi byt vyssi jak ta spodni!. Zadej znovu.")
    else:
        break

cislo = random.randint(od, do)
pokusy = 0

print("Uhodni cislo mezi", od, "az", do, ", (pouze cela cisla)")

while True:                                                                          #zajisti opakovano donekonecna
    tip = int(input("Tipni nezname cislo: "))
    pokusy = pokusy + 1
    if not tip in range(od, do):                                                     #pouze pro srandu - aktivuje se pouze kdyz zadate cislo mimo rozsah od, do
        print("Mas alzheimra xddd")
        print("Hadas od:",od, "do:",do)
    if tip == cislo:
        print("Spravne!!")
        print("Cislo si uhodl na",pokusy, "pokusu.")
        break                                                                        #pokad se splni podminka, opakovani se prerusi
    elif tip < cislo:
        print("Cislo je vetsi, zvys svuj tip")
    else:
        print("Cislo je mensi, sniz svuj tip")