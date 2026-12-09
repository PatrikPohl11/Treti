popis programu:
 - klasicke kamen nuzky akorat v pythonu
    - hrac vybere napsanim jednu ze 3 moznosti a bot nahodne
    - bud hrac prohraje ci vyhraje (nebo muze nastat taky remiza)

changelog:

  V2:
    - přidan system opakovani (na zacatku zvolis pocet kol), kola se zatim neukladaji takze vyhry si musis spocitat sam

  V3:
    - pridan system vyher
        - kazda vyhra se ulozi a na konci program vypise jestli si vahral/prohral celou hru (nebo hra skoncila remizou)

  V3.1:
    - opraveno: spatne pocitani celkove vyhry/prohry pri remizach (když hra skoncila remizou hraci bod pricetlo ale "botovi ne" - takže pri pocitani vyher mohla nastat situace že hrac vyhraje i když by mel vyhrat bot)

  V3.2
    - pokročilejší systém výher
        - přibylo počítadlo remíz
        - nakonci při vypisování výher vypisuje kompletně kdo kolikrát vyhrál i s remizy