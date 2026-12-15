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
