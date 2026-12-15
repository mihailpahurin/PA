# Kirjuta funktsioon is_prime, mis võtab ühe argumendi – arvu vahemikus 0 kuni 1000. Funktsioon tagastab True, kui arv on algarv, ja False muul juhul. Kui arv on kordarv, kuva ka selle jagajad.
def is_prime(n):
    if n < 2:
        return False

    jagajad = []

    for i in range(2, n):
        if n % i == 0:
            jagajad.append(i)

    if len(jagajad) == 0:
        return True
    else:
        return False, jagajad



print(is_prime(7))
print(is_prime(12))


# Kirjuta funktsioon XOR_cipher, mis võtab 2 argumenti: krüpteeritava sõne ja võtme (arvu). Funktsioon tagastab krüpteeritud sõne: iga täht muudetakse XOR-tehtega (^) võtme abil. Kirjuta ka funktsioon XOR_uncipher, mis taastab krüpteeritud tekstist ja võtmest algse sõne.
def XOR_cipher(tekst, voti):
    tulemus = ""

    for taht in tekst:
        tulemus += chr(ord(taht) ^ voti)

    return tulemus


def XOR_uncipher(tekst, voti):
    tulemus = ""

    for taht in tekst:
        tulemus += chr(ord(taht) ^ voti)

    return tulemus



print(XOR_cipher("Tere", 5))
print(XOR_uncipher("Q`w`", 5))
print(XOR_cipher("Kass", 3))
print(XOR_uncipher(XOR_cipher("Kass", 3), 3))


#Kirjuta funktsioon password_check, mis võtab argumendiks parooli ja tagastab loendi, mis paroolis puudu on. Heas paroolis on vähemalt 8 märki, vähemalt üks number ja vähemalt üks suur täht. Kui parool on hea, tagasta tühi loend.
def password_check(parool):
    puuduvad = []

    if len(parool) < 8:
        puuduvad.append("vähemalt 8 märki")

    if not any(taht.isdigit() for taht in parool):
        puuduvad.append("number")

    if not any(taht.isupper() for taht in parool):
        puuduvad.append("suur täht")

    return puuduvad



print(password_check("tere12"))
print(password_check("Tere2026!"))


# Kirjuta funktsioon fibonacci, mis võtab argumendi n ja tagastab loendi Fibonacci jada n esimesest arvust. Esimesed kaks arvu on 0 ja 1, iga järgmine on kahe eelmise summa.
def fibonacci(n):
    arvud = []

    a = 0
    b = 1

    for i in range(n):
        arvud.append(a)
        a, b = b, a + b

    return arvud



print(fibonacci(9))
print(fibonacci(5))



#Kirjuta funktsioon gcd, mis võtab kaks täisarvu ja tagastab nende suurima ühisteguri. Kasuta Eukleidese algoritmi: kuni b ei ole 0, asenda a, b → b, a % b. Funktsiooni math.gcd() kasutada ei tohi.
def gcd(a, b):
    while b != 0:
        a, b = b, a % b

    return abs(a)



print(gcd(48, 18))
print(gcd(100, 25))
