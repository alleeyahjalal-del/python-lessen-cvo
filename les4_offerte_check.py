# offerte_check.py – werfevaluatie systeem

winst_input = input("Geschatte winst (€): ")
personeel_input = input("Beschikbaar personeel (aantal): ")
risico = input("Risicofactor (Laag / Medium / Hoog): ").lower()

# inputvalidatie
if winst_input.isdigit():
    winst = int(winst_input)
else:
    print("❌ Ongeldige winst → 0 gebruikt")
    winst = 0

if personeel_input.isdigit():
    personeel = int(personeel_input)
else:
    print("❌ Ongeldig personeel → 0 gebruikt")
    personeel = 0

# beslissingsboom
if risico == "hoog" and winst < 10000:
    beslissing = "GEWEIGERD"
elif personeel < 3:
    beslissing = "ON HOLD"
else:
    beslissing = "GOEDGEKEURD"

print("\n--- PROJECT EVALUATIE ---")
print(f"Winst: €{winst}")
print(f"Personeel: {personeel}")
print(f"Risico: {risico.capitalize()}")
print(f"Beslissing: {beslissing}")