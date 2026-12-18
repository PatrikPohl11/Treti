import random

cislo = random.randint(1, 10)
pokusy = 0

print("Uhodni cislo mezi 1 az 10, (pouze cela cisla)")

while True:                                                                         #zajisti opakovano donekonecna
    tip = int(input("Tipni nezname cislo: "))
    pokusy = pokusy + 1
    if tip == cislo:
        print("Spravne!!")
        print("Cislo si uhodl na",pokusy, "pokusu.")
        break                                                                        #pokad se splni podminka, opakovani se prerusi
    elif tip < cislo:
        print("Cislo je vetsi, zvys svuj tip")
    else:
        print("Cislo je mensi, sniz svuj tip")