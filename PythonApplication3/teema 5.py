from Minu_Oma_Moodul import *

# Funktsioon tervita()
kasutaja=input("Sisesta oma nimi: ")
tervita(kasutaja)


# Funktsioon korruta()
print(korruta(5, 10))

korrutis=korruta(3,4)
print(korrutis)

arv1=float(input("sisesta esimene arv: "))
arv2=float(input("sisesta teine arv: "))
print(korruta(arv1, arv2))


# Funktsioonid nelinurk()
l=float(input("Laius: "))
k=float(input("Kõrgus: "))
S, P=nelinurk(l, k)
print(f"Nelinuurga pidala on: {S}")
print(f"Nelinuurga perimeeter on: {P}")

# Funktsioon tervita_keelega()
nimi=inpit("Sisesta oma nimi: ")
tervita_keelega(nimi)

keel=input("Sisesta oma eelistatud keel (et/en/ru): ")
tervita_keelega(nimi, keel)

#funktsioon arvuta_käibemaks()
while True:
    try:
        hind = float(input("sisesta toote hind ilma käibemaksuta"))
        if hind<0:
            print("hind ei saa olla negatiivne. Proovi uuesti.")
            continue
        break
    except ValueError:
        print("Palun sisesta kehtiv arv.")
käibemaks = arvuta_käibemaks(hind)
print(f"Toote käibemaks on: {käibemaks}")

# rekursiivsed funktsioonid faktoriaal() ja loenda()
N=faktoriaal(6)
print(N)

print(loenda(10))