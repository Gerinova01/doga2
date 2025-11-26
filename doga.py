#B csoport
#Olvasunk be billentyűzetről egész számokat, és tároljuk őket egy listában! A bevitel végét a 0 jelezze.
#Majd oldjuk meg a következő feladatokat!Minden feladat előtt a program írja ki a feladat sorszámát!

#1. Volt-e -10 és -15 közé eső szám a beírtak között?
#2. Írjuk ki az utolsó 2-vel és 5-tel osztható szám indexét!
#3. Hány darab 20-nál nagyobb számot írtak be?
#4. Melyik és hányadik volt a legkisebb beírt pozitív egész szám?
#5. Mennyi a negatív számok számok átlaga?

# szamok = int(input("Adj meg számoka egy-egy szóközzel elválasztva. A nulla jelezze a végét! "))
lista = [1, 6, 8, 85, 96, 45, 14, 25, 19, -13]

# for i in range (szamok):
#         szam = int(input())
#         lista.append(szam)


nagyobbmint20 = [i for i in lista if i > 20]
print(nagyobbmint20)
osszeg = sum(i > 20 for i in lista)
print(osszeg)

