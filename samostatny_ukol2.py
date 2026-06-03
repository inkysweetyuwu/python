print("Konfigurátor zdícího systému")
print("****************************")

jmeno = "stavebnik"
heslo = "stavba"
plocha_tvarnice = 0.1

uziv_jmeno = input("Vlož uživatelské jméno: ")
zadane_heslo = input("Vlož heslo: ")
print("")

if uziv_jmeno == jmeno and zadane_heslo == heslo:
    delka_steny = float(input("Zadejte délku stěny(metry): "))
    vyska_steny = float(input("Zadejte výšku stěny(metry): "))
    vyska_okna = float(input("Zadejte výšku okna(metry): "))
    sirka_okna = float(input("Zadejte šířku okna(metry): "))
     
    plocha_sten = delka_steny * vyska_steny
    plocha_okna =  vyska_okna * sirka_okna
    pocet_tvarnic =  (plocha_sten - plocha_okna) / plocha_tvarnice

    print(f"Plocha stěny včetně okna: {plocha_sten} m^2")
    print(f"Plocha okna: {plocha_okna} m^2")
    print(f"Plocha stěny bez okna: {plocha_sten - plocha_okna} m^2")
    print(f"Počet tvárnic potřebných k vyzdění plochy stěny: {pocet_tvarnic} ks")
    
    print("")

    print("Dostupnost materiálu na pobočkách v ČR")
    print("**************************************")

    print(("|{:<20}|{:<25}|{:<25}|".format("Město", "Druh materiálu", "Počet kusů na pobočce")))
    print("**************************************************************************")
    Praha = 500
    Brno = 300
    Ostrava = 700
    if pocet_tvarnic < Praha:
        print(("|{:<20}|{:<25}|{:<25}|".format("Praha", "tvárnice", str(Praha))))
    if pocet_tvarnic < Brno:
        print(("|{:<20}|{:<25}|{:<25}|".format("Brno", "tvárnice", str(Brno))))
    if pocet_tvarnic < Ostrava:
        print(("|{:<20}|{:<25}|{:<25}|".format("Ostrava", "tvárnice", str(Ostrava))))
    if pocet_tvarnic > Praha and pocet_tvarnic > Brno and pocet_tvarnic > Ostrava:
        print("Žádná pobočka nemá dost materiálu.")
else:
    print("Zadali jste chybné jméno nebo heslo")
    

