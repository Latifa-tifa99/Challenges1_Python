Article = input("L'article achetée : ")
Prix = float(input("Le prix : "))
Quantité = int(input("La quantité : "))
print("Remise en % : 10")
Total = Prix * Quantité
print(f"{Quantité} * {Article}")
print(f"Total: {Total} DH")

if Quantité >= 2:
    Remise = Total * 10/100
    print(f"Remise : {Remise} DH")
    a_payer = Total - Remise
    print(f"A payer : {a_payer} DH")


