# eesnimi=input("sisesta eesnimi: ")
# if eesnimi.lower() == "juku":
#     print("Läheme Jukuga kinno!")
#     if eesnimi.isupper():
#         print("Ära kirju, Juku!")
#     elif eesnimi.islower():
#         print("Ära sosista, Juku!")
#         vanus=int(input(f"kui vana on {eesnimi}? "))
#         if 0<vanus<6:
#             pilet="tasuta pilet"
#         elif 6<=vanus<14:
#             pilet="lapsepilet"
#         elif 14<=vanus<56:
#             pilet="taispilet"
#         elif vanus>=65:
#             pilet="sooduspilet"
#         else:
#             pilet="tundmatu pilet"
#         print(f"{eesnimi} vajab {pilet}.")
#     else:
#         print("täna kinno ei minda.")

# pinginaabrid=["Mait","Kati"]
# nimi1=input("sisesta nimi: ")
# nimi2=input("sisesta nimi: ")
# if nimi1.isalpha() and nimi2.isalpha():
#     print(f"tere {nimi1.capitalize()} ja {nimi2.capitalize()}")
#     nimi1=nimi1.capitalize()
#     if nimi1 in pinginaabrid and nimi2.capitalize() in pinginaabrid:
#         print(f"{nimi1} ja {nimi2} on pinginaabrid")
#     else:
#         print("Nad ei ole pinginaabrid")
# else:
#     print("Viga: nimed on valesti sisestatud! Kasuta ainult tähed")


try:
    pikkus=float(input("sisesta pikkus: "))
    laius=float(input("Sisesta laius: "))
    pindala=round(pikkus*laius, 2)
    print(f"Pindala no {pindala}")
    remont=input("Kas soovid remonti teha? (jah/ei)").lower()
    if remont=="jah":
        print("Teeme remonti")
        try:
            rm_hind=float(input("Sisesta ruutmeetri hind: "))
            hind=round(pindala*rm_hind,2)
            print(f"Põranda vahetamise hind on {hind} €")
            ise=input("Kas teeb remondi is?(jah/ei)").lower()
            if ise=="jah":
                print(f"Põrenda vahetamise hind on saama {hind} €")
            else:
                try:
                    töö_hind=float(input("töö hind: "))
                    koguhind=round(hind+pindala*töö_hind,2)
                    print(f"Remondi koguhind koos tööga on {koguhind}")
                except ValueError:
                    print("Tööhind on ujukomarv")
             
            

        except ValueError:
            print("Viga: ruutmeetri hind in arv")
    else:
        print("remonti ei tehta!")
except ValueError:
    print("viga:kasuta numbreid nikkuse ja laiuse sisestamiseks")




