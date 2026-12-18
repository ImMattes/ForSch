vek = int(input("Zadej svůj věk"))

if not (0 <= vek <= 120):
    print("neplatnáý věk")
elif vek < 6:
    kategorie = "předškolák"
    zakladni_cena = 0.0
elif vek < 18:
    kategorie = "student"
    zakladni_cena = 50.0
elif vek < 66:
    kategorie = "dospělý"
    zakladni_cena = 75.0
elif vek < 66:
    kategorie = "senior"
    zakladni_cena = 100.0

karta = input("Máte slevovou kartu? (ano/ne):").strip().lower()
cena_po_sleve = zakladni_cena * 0.8 if karta == "ano" else zakladni_cena

print(f"Vaše kategorie: {kategorie}")
print(f"Základní cena: {zakladni_cena:.2f} Kč")
print(f"Cena po slevě: {cena_po_sleve:.2f} Kč")