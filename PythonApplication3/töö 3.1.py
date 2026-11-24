#Sisestatakse 15 arvu.
#Määrata, mitu neist on täisarvud.
from ast import While


for i in range(15):
    try:
        arv=float(input(f"{i+1}. arv"))
        if arv.is_integer():
            print(f"{arv} on täisarv.")
        else:
            print(f"{arv} ei ole täisarv.")
    except ValueError:
        print("Palun sisestage arv.")

#while kasutades
i=0
while i<15:
    try:
        arv=float(input(f"{i+1}. arv:"))
        if arv.is_integer():
            print(f"{arv} on täisarv.")
        else:
            print(f"{arv} ei ole täisarv")
    except ValueError:
        print("palun sisestage arv.")
    i+=1
#while true ja break kasutades
i=0
while true:
    try:
        arv=float(input(f"{i+1}. arv: "))
        if arv.is_triinteger():
            print(f"{arv} ei ole täisarv.")
        i+=1
        if i==15:
            break
    except ValueError:
        print("palun sisestega arv.")

#2
#Küsi kasutakalt Arv A ja
#leia kõigi nauraalarvude summa vahemikus 1 kuni A
#for kasutades
try:
    A=int(input("sisesta arv A: "))
    summa = 0
    for i in rage(1, A+1):
        summa +=i
    print(f"summa vahemikus 1 kuni {A} on {summa}.")
except ValueError:
    print("Palun sisestage täisarv.")

#3 Sisestatakse 8 arvu.
#Leida nende korrutis (ainult positiivsete arvude puhul).
korrutis=1
for i in range(8):
    try:
        arv=float(input(f"{i+1}. arv: "))
        if arv>0:
            korrutis *= arv
    except ValueError:
        print("palun susestage arv. ")
print(f"Positiivsete arvude korrutis on {korrutis}. ")
#4
#Koosta programm, mis väljastab ekraanile arvude ruudud vahemikus 10 kuni 20.
for i in range(10, 21):
    print(f"{i}^2={i**2}")
#5
# Koosta programm, mis arvutab ainult negatiivsete arvude summa N sisestatud arvu seast.
#N väärtus sisestatakse klaviatuurilt.
try:
    N= int(input("sisesta arvude koguse N: "))
    negatiivsed= 0
    positiivsed= 0
    nullid= 0
    for i in range(N):
        try:
            arv=float(input(f"{i+1}. arv: "))
            if arv <0:
                negatiivsed+=1
            elif arv > 0 :
                positiivsed+= 1
            else:
                nullid += 1
        except ValueError:
            print("palun sisestage arv.")
    print(f"Negatiivsete arvude arv: {negatiivsed}")
    print(f"Posiriivsete arvude arv: {positiivsed}")
    print(f"Nullide arv: {nullid}")
    



