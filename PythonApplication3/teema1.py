

# nimi = input("Mis on sinu nimi? ")
# elukoht = input("Kus sa elad? ")
# print(nimi.capitalize(), "elab", elukoht.capitalize())




# temperatuur = -3.5
# linn = "Tartu"
# klass = 11
# on_puhkus = False
#
# print(type(temperatuur))
# print(type(linn))
# print(type(klass))
# print(type(on_puhkus))




# import random
#
# taring1 = random.randint(1, 6)
# taring2 = random.randint(1, 6)
#
# print("Esimene taring:", taring1)
# print("Teine taring:", taring2)
# print("Summa:", taring1 + taring2)




# import math
#
# r = float(input("Sisesta kera raadius: "))
# V = 4 / 3 * math.pi * r ** 3
# print("Kera ruumala:", round(V, 2))




# h1 = 4
# h2 = 5
# h3 = 3
# keskmine = (h1 + h2 + h3) / 3
# print("Keskmine:", keskmine)




# import math
# print("Kuubi karakteristikud")
# a = float(input("Sisesta kuubi serva pikkus => "))
# S = 6 * a ** 2
# print("Kuubi pindala:", S)
# V = a ** 3
# print("Kuubi ruumala:", V)
# d = a * math.sqrt(3)
# print("Kuubi ruumdiagonaal:", round(d, 2))



# try:
#     a = float(input("Ruudu külg: "))
#     print("Ümbermõõt:", 4 * a)
# except ValueError:
#     print("Palun sisesta arv!")




# from datetime import date
# tana = date.today()
# print(tana.strftime("%d.%m.%Y"))
# print("Kuu number:", tana.month)




# print("Algne avaldis:", 10 - 4 / 2 + 3 * 2)
# print("Variant 1:", (10 - 4) / 2 + 3 * 2)
# print("Variant 2:", 10 - (4 / 2 + 3) * 2)
# print("Variant 3:", (10 - 4) / (2 + 3) * 2)




# import math
# staadion = 400
# paberi_laius = 21
# staadion_cm = staadion * 100
# lehtede_arv = staadion_cm / paberi_laius
# print("Vaja läheb", math.ceil(lehtede_arv), "paberilehte")




# sekundid = int(input("Sisesta sekundid: "))
# tunnid = sekundid // 3600
# minutid = (sekundid % 3600) // 60
# sekundid_jaak = sekundid % 60
# print(tunnid, "h", minutid, "min", sekundid_jaak, "s")




# salm = """Tere hommikust
# ilusat päeva
# head tuju kõigile"""
#
# print(salm.upper())
# print(salm.title())



# from datetime import datetime, timedelta
#
# PUNANE = 5
# PUNANE_KOLLANE = 2
# ROHELINE = 5
# KOLLANE = 2
#
# aeg = datetime.now()
# print("Foor käivitati kell", aeg.strftime("%H:%M:%S"))
#
# print(aeg.strftime("%H:%M:%S"), "punane -", PUNANE, "s")
# aeg += timedelta(seconds=PUNANE)
#
# print(aeg.strftime("%H:%M:%S"), "punane ja kollane -", PUNANE_KOLLANE, "s")
# aeg += timedelta(seconds=PUNANE_KOLLANE)
#
# print(aeg.strftime("%H:%M:%S"), "roheline -", ROHELINE, "s")
# aeg += timedelta(seconds=ROHELINE)
#
# print(aeg.strftime("%H:%M:%S"), "kollane -", KOLLANE, "s")
# aeg += timedelta(seconds=KOLLANE)
#
# tsukkel = PUNANE + PUNANE_KOLLANE + ROHELINE + KOLLANE
# print("Tsükli pikkus:", tsukkel, "s")
# print("Järgmine tsükkel algab kell", aeg.strftime("%H:%M:%S"))



# from datetime import datetime, timedelta
#
# POLEB = 1
# KUSTUNUD = 1
# aeg = datetime.now()
#
# print("Ööreþiim algas kell", aeg.strftime("%H:%M:%S"))
#
# print(aeg.strftime("%H:%M:%S"), "kollane põleb -", POLEB, "s")
# aeg += timedelta(seconds=POLEB)
#
# print(aeg.strftime("%H:%M:%S"), "kõik tuled kustunud -", KUSTUNUD, "s")
# aeg += timedelta(seconds=KUSTUNUD)
#
# print(aeg.strftime("%H:%M:%S"), "kollane põleb -", POLEB, "s")
# aeg += timedelta(seconds=POLEB)
#
# print(aeg.strftime("%H:%M:%S"), "kõik tuled kustunud -", KUSTUNUD, "s")
#
# vilkumisi_minutis = 60 // (POLEB + KUSTUNUD)
# vilkumisi_oos = 7 * 3600 // (POLEB + KUSTUNUD)
#
# print("Vilkumisi minutis:", vilkumisi_minutis)
# print("Vilkumisi öö jooksul:", vilkumisi_oos)



# PUNANE = 5
# PUNANE_KOLLANE = 2
# ROHELINE = 5
# KOLLANE = 2
#
# paev = 17 * 3600
# tsukkel = PUNANE + PUNANE_KOLLANE + ROHELINE + KOLLANE
#
# tais_tsukleid = paev // tsukkel
# jaak = paev % tsukkel
#
# rohelise_kordi = tais_tsukleid
# roheline_kokku = rohelise_kordi * ROHELINE
# tunnid = roheline_kokku / 3600
#
# print("Täistsükleid:", tais_tsukleid)
# print("Ülejäänud sekundid:", jaak)
# print("Roheline tuli süttib:", rohelise_kordi, "korda")
# print("Roheline põleb kokku:", round(tunnid, 1), "tundi")


