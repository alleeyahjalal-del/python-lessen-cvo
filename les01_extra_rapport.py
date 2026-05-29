servernaam = input("Servernaam: ")
ip = input("IP-adres: ")

ram_totaal = float(input("Totaal RAM (GB): "))
ram_gebruikt = float(input("Gebruikt RAM (GB): "))

disk_totaal = float(input("Totale schijfruimte (GB): "))
disk_gebruikt = float(input("Gebruikte schijfruimte (GB): "))

os = input("Besturingssysteem: ")
uptime = int(input("Uptime (dagen): "))
naam = input("Jouw naam: ")

# berekeningen
ram_vrij = ram_totaal - ram_gebruikt
ram_pct = (ram_gebruikt / ram_totaal) * 100

disk_vrij = disk_totaal - disk_gebruikt
disk_pct = (disk_gebruikt / disk_totaal) * 100

# layout
print("=" * 55)
print(f"{'SYSTEEMRAPPORT – CVO Vitant Monitoring':^55}")
print("=" * 55)

print(">> SERVER-INFO")
print(f"   Servernaam : {servernaam}")
print(f"   IP-adres   : {ip}")
print(f"   OS         : {os}")
print(f"   Uptime     : {uptime} dagen")

print("\n>> GEHEUGEN (RAM)")
print(f"   Totaal     : {ram_totaal:.1f} GB")
print(f"   Gebruikt   : {ram_gebruikt:.1f} GB  ({ram_pct:.1f}%)")
print(f"   Vrij       : {ram_vrij:.1f} GB")

print("\n>> SCHIJFRUIMTE")
print(f"   Totaal     : {disk_totaal:.1f} GB")
print(f"   Gebruikt   : {disk_gebruikt:.1f} GB  ({disk_pct:.1f}%)")
print(f"   Vrij       : {disk_vrij:.1f} GB")

print("-" * 55)
print(f"Rapport gegenereerd door: {naam}")
print("-" * 55)