while True:
    print("\nTee valik: ")
    print("1. Sisestatakse 15 arvu")
    print("2. Küsi kasutajalt arv")
    print("3. Sisestatakse 8 arvu")
    print("4. Koosta programm, mis väljastab ekraanile")
    print("5. Koosta programm, mis arvutab ainult")
    print("6. Väljastada ekraanile arvud, mis on K-ga jaguvad vahemikust [A, B]") 
    print("7. Koosta programm, mis prindib tollide ja sentimeetrite")
    print("8. Panka pandi S eurot 3% intressiga") 
    print("9. Klaviatuurilt sisestatakse 10 arvu paari") 
    print("10. Leia kahekohaliste paaritute arvude korrutis, mis on jaguvad juhuslikult genereeritud arvuga.") 
    print("11. Leia kõik naturaalarvud 100-st kuni 1000-ni, mis on 7-ga jaguvad")
    print("12. Koosta programm, mis arvutab korrutise arvudest 1 kuni N")
    print("0. Välju")

    valik = input("Vali tegevus: ")
    if valik == "0":
        break
# 1
# Sisestatakse 15 arvu.
# Määrata, mitu neist on täisarvud.
#for  kasutades
    elif valik == "1":
        for i in range(15):
            try:
                arv=float(input(f"{i+1}. arv: "))   
                if arv.is_integer():
                    print(f"{arv} on täisarv.")
                else:
                    print(f"{arv} ei ole täisarv.")
            except ValueError:
                print("Palun sisestage arv.")

#while  kasutades
        i = 0
        while i < 15:
            try:
                arv = float(input(f"{i + 1}. arv: "))
                if arv.is_integer():
                    print(f"{arv} on täisarv.")
                else:
                    print(f"{arv} ei ole täisarv.")
            except ValueError:
                print("Palun sisestage arv.")
            i += 1

#while  True  ja break  kasutades
        i = 0
        while True:
            try:
                arv = float(input(f"{i + 1}. arv: "))
                if arv.is_integer():
                    print(f"{arv} on täisarv.")
                else:
                    print(f"{arv} ei ole täisarv.")
                i += 1  # arvu lugemine,ainult siis kui sisestus on õige
                if i==15:
                    break
            except ValueError:
                print("Palun sisestage arv.")
#2
#Küsi kasutajalt arv A ja 
#leia kõigi naturaalarvude summa vahemikus 1 kuni A
#for  kasutades
    elif valik == "2":
        try:
            A = int(input("Sisesta arv A: "))
            summa = 0
            for i in range(1, A + 1):
                summa += i
            print(f"Summa vahemikus 1 kuni {A} on {summa}.")
        except ValueError:
            print("Palun sisestage täisarv.")

#3
# Sisestatakse 8 arvu.
# Leida nende korrutis (ainult positiivsete arvude puhul).
    elif valik == "3":
        korrutis=1
        for i in range(8):
            try:
                arv = float(input(f"{i + 1}. arv: "))
                if arv > 0:
                    korrutis *= arv
            except ValueError:
                print("Palun sisestage arv.")
        print(f"Positiivsete arvude korrutis on {korrutis}.")

#4
# Koosta programm, mis väljastab ekraanile 
# arvude ruudud vahemikus 10 kuni 20.  10^2, 11^2, 12^2, …, 20^2
#for
    elif valik == "1":
        for i in range(10, 21):
            print(f"{i}^2 = {i**2}")
#while
        i = 10
        while i <= 20:
            print(f"{i}^2 = {i**2}")
            i += 1
#5 
#Koosta programm, mis arvutab ainult negatiivsete arvude summa N sisestatud arvu seast.
#N väärtus sisestatakse klaviatuurilt.
#õpilased kirjutavad ise

#6
#Klaviatuurilt sisestatakse N arvu.
# Koosta programm, mis määrab sisestatud arvude seast:
# negatiivsete arvude arvu,
# positiivsete arvude arvu,
# nullide arvu.
# (N väärtus sisestatakse klaviatuurilt.)
    elif valik == "5":
        try:
            N = int(input("Sisesta arvude kogus N: "))
            negatiivsed = 0
            positiivsed = 0
            nullid = 0
            for i in range(N):
                try:
                    arv = float(input(f"{i + 1}. arv: "))
                    if arv < 0:
                        negatiivsed += 1
                    elif arv > 0:
                        positiivsed += 1
                    else:
                        nullid += 1
                except ValueError:
                    print("Palun sisestage arv.")
            print(f"Negatiivsete arvude arv: {negatiivsed}")
            print(f"Positiivsete arvude arv: {positiivsed}")
            print(f"Nullide arv: {nullid}")
        except ValueError:
            print("Palun sisestage täisarv.") 

#Väljastada ekraanile arvud, mis on K-ga jaguvad vahemikust [A, B]
    elif valik == "6":
        a=int(input("sisesta A: "))
        b=int(input("sisesta B: "))
        c=int(input("sisesta C: "))
        for i in range(a, b + 1):
            if i % c == 0:
                print("jagu")
            else:
                print("ei jagu")

#Koosta programm, mis prindib tollide ja sentimeetrite teisendustabeli
#(1 toll = 2,5 cm) väärtuste jaoks 1 kuni 20 tolli.
    elif valik == "7":
        print("Tollid / Sentimeetrid")

        for toll in range(1, 21):
            cm = toll * 2.5
            print(f"{toll:6} - {cm:12.1f}")

#Panka pandi S eurot 3% intressiga.
#Määrata, kui suureks summa muutub N aasta järel.
    elif valik == "8":
        S = float(input("Sisesta esialgne summa (S eurot): "))
        N = int(input("Sisesta aastate arv (N): "))
        summa = S * (1.03 ** N)
        print(f"Summa {N} aasta järel on: {summa:.2f} eurot")

#Klaviatuurilt sisestatakse 10 arvu paari.
#Võrdle igas paaris olevaid arve ja väljasta neist suurem arv.
    elif valik == "9":
        for i in range(1, 11):
            print(f"Paar {i}:")
            a = float(input("  Sisesta esimene arv: "))
            b = float(input("  Sisesta teine arv: "))
    
            suurem = max(a, b)
            print("  Suurem arv on:", suurem)


#Leia kahekohaliste paaritute arvude korrutis, mis on jaguvad juhuslikult genereeritud arvuga.
    elif valik == "10":
        import random
        juhuslik = random.randint(2, 50)
        print("Juhuslikult genereeritud arv:", juhuslik)
        korrutis = 1
        leitud = False
        for arv in range(11, 100, 2):
            if arv % juhuslik == 0:
                korrutis *= arv
                leitud = True
                print("Sobiv arv:", arv)
        if leitud:
            print("Sobivate arvude korrutis on:", korrutis)
        else:
            print("Selliseid kahekohalisi paarituid arve ei leitud.")


#Leia kõik naturaalarvud 100-st kuni 1000-ni, mis on 7-ga jaguvad.
#Arvuta ka nende arv ja summa.
    elif valik == "11":
        kogus = 0  
        summa = 0  
        print("7-ga jaguvad arvud vahemikus 100 kuni 1000:")
        for arv in range(100, 1001):
            if arv % 7 == 0:
                print(arv, end=" ")
                kogus += 1
                summa += arv
        print("\n")  
        print("Arvude kogus (arv):", kogus)
        print("Arvude summa:", summa)

#Koosta programm, mis arvutab korrutise arvudest 1 kuni N.
#N väärtus genereeritakse juhuslikult.
    elif valik == "12":
        import random
        N = random.randint(1, 10)
        korrutis = 1
        for arv in range(1, N + 1):
            korrutis *= arv
        print(f"Juhuslik arv N on: {N}")
        print(f"Arvude korrutis 1 kuni {N} on: {korrutis}")