import random

cislo = random.randint(1, 10)

print("Uhodni cislo mezi 1 az 10, pouze cela cisla")

while True:                                                                         #zajisti opakovano donekonecna
    tip = int(input("Tipni nezname cislo: "))
    if tip == cislo:
        print("Spravne!!")
        break                                                                        #pokad se splni podminka, opakovani se prerusi
    elif tip < cislo:
        print("Cislo je vetsi, zvys svuj tip")
    else:
        print("Cislo je mensi, sniz svuj tip")