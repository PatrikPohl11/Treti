import random

cislo = random.randint(1, 10)

print("Uhodni cislo mezi 1 az 10, pouze cela cisla")

while True:
    tip = int(input("Tipni nezname cislo: "))
    if tip == cislo:
        print("Spravne!!")
        break
    else:
        print("Spatne, cislo je jine")