monnaie_a_rendre = int(input("Monnaie à rendre : "))
billets_pieces = [50, 20, 10, 5, 2, 1]
for x in billets_pieces:
    if monnaie_a_rendre >= x:
        nombre = monnaie_a_rendre // x
        monnaie_a_rendre = monnaie_a_rendre % x
        if nombre>0 :
            if x in (50, 20):
                print(f"Billets de {x}: {nombre}")
            else:
                print(f"Pièces de {x} : {nombre} ")

