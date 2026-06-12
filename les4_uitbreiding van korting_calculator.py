# korting_calculator.py – uitbreiding met klantsegmentatie + inputvalidatie

bedrag_input = input("Geef de prijs in (€): ")

if bedrag_input.isdigit():
    bedrag = int(bedrag_input)
else:
    print("❌ Ongeldige invoer, bedrag wordt 0.")
    bedrag = 0

volumekorting_input = input("Geef de volumekorting (%): ")

if volumekorting_input.isdigit():
    volumekorting = int(volumekorting_input)
else:
    print("❌ Ongeldige invoer, volumekorting wordt 0.")
    volumekorting = 0

klanttype = input("Geef klanttype in (Standaard, Zilver, Goud): ").lower()

# basis korting
totaal_korting = volumekorting

# klantsegmentatie (U1)
if klanttype == "goud":
    totaal_korting += 5
elif klanttype == "zilver":
    totaal_korting += 2
# standaard krijgt geen extra korting

korting_bedrag = bedrag * totaal_korting / 100
eindprijs = bedrag - korting_bedrag

print("\n--- RESULTAAT ---")
print(f"Oorspronkelijke prijs: €{bedrag}")
print(f"Totaal korting: {totaal_korting}%")
print(f"Korting bedrag: €{korting_bedrag:.2f}")
print(f"Eindprijs: €{eindprijs:.2f}")