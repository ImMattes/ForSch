jmena = ["Petr", "Tomáš", "Klára"]

jmena.insert(1, "Anna")

print(jmena)

print("======================")

zvirata = ["pes", "kočka"]
nova_zvirata = ["králík", "had", "kůň"]

zvirata.extend(nova_zvirata)
print(zvirata)

print("======================")

hry = ["Minecraft", "Terraria", "Roblox", "Portal", "Subnautica"]

hry.remove("Roblox")

posledni_polozka = hry.pop(1)

print(hry)
print(posledni_polozka) # tam záelží kterou myslíš ale hádám že jsi myslel tu kterou jsem měl uložit.

print("======================")

nakup = ["mléko", "chléb", "sýr", "jablka", "máslo"]

print("Tu je nákupní seznam:", nakup)

 
otazka_1 = input("Pokud chceš cokoliv odstrnit jen napiš co (nebo napiš 'nic'):")
otazka_2 = input("Pokud chceš cokoliv přidat napiš co (nebo napiš 'nic'):")

if otazka_1 == "nic":

    if otazka_1 not in nakup:
        print("Nelze odstranit věc která není v seznamu.")

    elif otazka_1 in nakup:
        nakup.remove(otazka_1)


if otazka_2 != 'nic':
    nakup.append(otazka_2)

print(nakup)