getal1 = int(input("Geef het eerste getal: "))
getal2 = int(input("Geef het tweede getal: "))

som = getal1 + getal2
verschil = getal1 - getal2
product = getal1 * getal2
deling = getal1 / getal2

print("Som:", som)
print("Verschil:", verschil)
print("Product:", product)
print("Deling:", deling)


if getal1 % 2 == 0:
    print("even")
else:
    print("oneven")

print("Kwadraat:", getal1 ** 2)