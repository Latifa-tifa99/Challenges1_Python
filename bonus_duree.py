dure = float(input("Duré en secondes : "))
heure = dure // 3600 
min = (dure % 3600) // 60
second = dure % 60
print(f"{heure} h {min} min {second} s")