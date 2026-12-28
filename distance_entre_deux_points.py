import math 

x1 = int(input("donner le point x1 :"))
x2 = int(input("donner le point x2 :"))
y1 = int(input("donner le point y1 :"))
y2 = int(input("donner le point y2 :"))

distance = math.sqrt(((x2-x1)**2 ) + ((y2-y1)**2))

print (f"Distance : {distance:.2f}")
