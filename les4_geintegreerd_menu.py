# geintegreerd_menu.py – gemaakt door [jouw naam]

while True:
    print("\n" + "=" * 45)
    print(" HOOFDMENU ERPM-SYSTEEM PRIMABOUW")
    print("=" * 45)
    print("1) BTW-Calculator (Les 3)")
    print("2) Kortingscalculator (Les 4)")
    print("3) Werf- & Stellingveiligheid (Les 4)")
    print("4) Applicatie afsluiten")
    print("=" * 45)

    keuze = input("Maak uw keuze (1-4): ")

    if keuze == "1":
        print("\n--- [OPSTARTEN BTW-CALCULATOR] ---")

        bedrag = float(input("Geef het bedrag exclusief BTW in: "))
        btw_tarief = float(input("Geef het BTW-tarief in (%): "))

        btw_bedrag = bedrag * btw_tarief / 100
        totaal = bedrag + btw_bedrag

        print(f"Bedrag exclusief BTW: €{bedrag:.2f}")
        print(f"BTW-bedrag: €{btw_bedrag:.2f}")
        print(f"Totaal inclusief BTW: €{totaal:.2f}")

    elif keuze == "2":
        print("\n--- [OPSTARTEN KORTINGSCALCULATOR] ---")

        prijs = float(input("Geef de oorspronkelijke prijs in: €"))
        korting = float(input("Geef het kortingspercentage in: "))

        korting_bedrag = prijs * korting / 100
        nieuwe_prijs = prijs - korting_bedrag

        print(f"Kortingsbedrag: €{korting_bedrag:.2f}")
        print(f"Prijs na korting: €{nieuwe_prijs:.2f}")

    elif keuze == "3":
        print("\n--- [OPSTARTEN WERF-VEILIGHEID] ---")

        helm = input("Draagt de werknemer een helm? (ja/nee): ").lower()
        veiligheidsschoenen = input(
            "Draagt de werknemer veiligheidsschoenen? (ja/nee): "
        ).lower()

        if helm == "ja" and veiligheidsschoenen == "ja":
            print("✅ Werknemer voldoet aan de veiligheidsvoorschriften.")
        else:
            print("❌ Werknemer voldoet NIET aan de veiligheidsvoorschriften.")

    elif keuze == "4":
        print("\nBedankt voor het gebruiken van het PrimaBouw systeem. Tot ziens!")
        break

    else:
        print("❌ Ongeldige keuze! Voer een cijfer van 1 tot en met 4 in.")
        