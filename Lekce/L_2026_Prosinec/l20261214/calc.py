cislo_1 = float(input("zadejte 1. cislo: "))
cislo_2 = float(input("zadejte 2. cislo: "))
operace = input("Zadejte operaci (+, -, *, /, //, %): ").strip()

match operace:
    case "+"  |  "plus":
        print(f"\nVysledek: {cislo_1} + {cislo_2} = {cislo_1 + cislo_2}")
    case "-"  |  "minus":
        print(f"\nVysledek: {cislo_1} - {cislo_2} = {cislo_1 - cislo_2}")
    case "*"  |  "krat":
        print(f"\nVysledek: {cislo_1} × {cislo_2} = {cislo_1 * cislo_2}")
    case "/"  |  "deleno":
        if cislo_2 == 0:
            print("\nChyba: Nelze delit 0")
        else:
            print(f"\nVysledek: {cislo_1} ÷ {cislo_2} = {cislo_1 / cislo_2}")
    case "//":
        if cislo_2 == 0:
            print("\nChyba: Nelze delit 0")
        else:
            print(f"\nVysledek: {cislo_1} // {cislo_2} = {cislo_1 // cislo_2}")
    case "%":
        if cislo_2 == 0:
            print("\nChyba: Nelze delit 0")
        else:
            print(f"\nVysledek: {cislo_1} % {cislo_2} = {cislo_1 % cislo_2}")