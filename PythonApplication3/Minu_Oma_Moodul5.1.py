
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



def password_check(parool):
    puuduvad = []

    if len(parool) < 8:
        puuduvad.append("vähemalt 8 märki")

    if not any(taht.isdigit() for taht in parool):
        puuduvad.append("number")

    if not any(taht.isupper() for taht in parool):
        puuduvad.append("suur täht")

    return puuduvad



def fibonacci(n):
    arvud = []

    a = 0
    b = 1

    for i in range(n):
        arvud.append(a)
        a, b = b, a + b

    return arvud



def gcd(a, b):
    while b != 0:
        a, b = b, a % b

    return abs(a)



def caesar(tekst, nihe):
    tulemus = ""

    for taht in tekst:
        if 'a' <= taht <= 'z':
            uus_taht = chr((ord(taht) - ord('a') + nihe) % 26 + ord('a'))
            tulemus += uus_taht
        else:
            tulemus += taht

    return tulemus
