from math import *


choix = int(input("Vous chercher l'hypoténuse: tapez 1; le grand coté: tapez 2; le petit coté : tapez 3: "))

if choix==1:
    a = int(input("Indiquer le grand coté du triangle: "))
    b = int(input("Indiquer le petit coté du triangle: "))
    print("---------------------------------")
    print("l'Hypoténuse est égale à: ", round(sqrt(a**2+b**2),2))

elif choix==2:
    a = int(input("Indiquer l'hypoténuse du triangle: "))
    b = int(input("Indiquer le petit coté du triangle: "))
    print("le grand coté est égal à: ",round(sqrt(a**2-b**2),2))
else:
    a = int(input("Indiquer l'hypoténuse du triangle: "))
    b = int(input("Indiquer le grand coté du triangle: "))
    print("le grand coté est égal à: ",round(sqrt(a**2-b**2),2))
