def tervita(nimi: str):
    """
    Funktsioon tervitab kasutajat nime järgi.
    nimi: string, kasutaja nimi
    """
    print(f"Tere, {nimi}!")


def korruta(a: float, b: float) -> float:
    """
    Funktsioon korrutab kaks arvu.
    a: float, esimene arv
    b: float, teine arv
    """
    return a * b

def nelinurk(laius: float, kõrgus: float) -> float:
    """
    funktsioon arvutab nelinurga S ja P.
    laius: float, nelinurga laius
    kõrgus:float, nelinurga kõrgus
    """
    if laius>0 and kõrgus>0:
        S=laius * kõrgus
        P=2*(laius+kõrgus)
    else:
            S=0
            P=0
    return S, P

def tervita_keelega(nimi: str, keel="et"):
    """
    Funktsioon tervitab kasutajat nime ja keele järgi.
    nimi: str, kasutaja nimi
    keel: str, kasutaja eelistatud keel, vaikimisi "et" (eesti keel)
    """
    if keel == "et":
        print(f"Tere, {nimi}!")
    elif keel == "en":
        print(f"Hello, {nimi}!")
    elif keel == "ru":
        print(f"привет, {nimi}!")
    else:
        print(f"Tere,{nimi}! (keel pole toetatud)")

#global muutuja/konstant
#PI = 3.14159
KAIBEMAKS=0.24
def arvuta_käibemaks(hind: float) -> float:
    """
    Funktsioon arvutab käibimaksu antud hinna põhjal.
    hind: float, toote hind ilma käibemaksuta
    """
    return round(hind * KAIBEMAKS, 2)

#rekursiivne funktsioon
def faktorial(n: int) -> int:

    """
    Funktsioon arvutab antud arvu faktoriaali.
    n: int, arv mille faktoriaali arvutame
    """
    if n==0:
        return 1
    else:
        return n*faktoriaal(n-1)

def faktorial(n: int) -> int:
    """
    Funktsioon arvutab antud arvu faktoriaali.
    n: int, arv mille faktoriaali arvutame
    """
    if n==0:
        print("Start!")
        return
    print(n)
    loenda(n-1)




    # Ülesanne 19. Alg- ja kordarvud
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


# Ülesanne 20. XOR-krüpteerimine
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


# Ülesanne 21. Parooli kontroll
def password_check(parool):
    puuduvad = []

    if len(parool) < 8:
        puuduvad.append("vähemalt 8 märki")

    if not any(taht.isdigit() for taht in parool):
        puuduvad.append("number")

    if not any(taht.isupper() for taht in parool):
        puuduvad.append("suur täht")

    return puuduvad


# Ülesanne 22. Fibonacci jada
def fibonacci(n):
    arvud = []

    a = 0
    b = 1

    for i in range(n):
        arvud.append(a)
        a, b = b, a + b

    return arvud


# Ülesanne 23. Suurim ühistegur
def gcd(a, b):
    while b != 0:
        a, b = b, a % b

    return abs(a)


# Ülesanne 24. Caesari šiffer
def caesar(tekst, nihe):
    tulemus = ""

    for taht in tekst:
        if 'a' <= taht <= 'z':
            uus_taht = chr((ord(taht) - ord('a') + nihe) % 26 + ord('a'))
            tulemus += uus_taht
        else:
            tulemus += taht

    return tulemus