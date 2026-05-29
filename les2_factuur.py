naam = input("Naam van de klant: ")
aantal = int(input("Aantal producten: "))
prijs = float(input("Prijs per stuk: "))
btw_pct = float(input("BTW percentage (bv 21, 12 of 6): "))

if aantal < 0:
    print("Fout: aantal producten kan niet negatief zijn.")
else:
    subtotaal = aantal * prijs
    btw = subtotaal * (btw_pct / 100)
    totaal = subtotaal + btw

    subtotaal = round(subtotaal, 2)
    btw = round(btw, 2)
    totaal = round(totaal, 2)

    print("===============================")
    print("Factuur voor:", naam)
    print("Aantal producten:", aantal)
    print("Prijs per stuk: €", round(prijs, 2))
    print("--------------------------------")
    print("Subtotaal: €", subtotaal)
    print("BTW (" + str(btw_pct) + "%): €", btw)
    print("TOTAAL: €", totaal)
    print("===============================")