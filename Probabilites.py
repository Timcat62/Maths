from random import *

#1.

#for i in range(100):
#    print(randint(1, 6))


#2.

#lancer = 0
#for i in range(3):
#    lancer = randint(1, 6) + lancer
#print(lancer)


#3

#lancer = 0
#for i in range(50):
#    for i in range(3):
#        lancer = randint(1, 6) + lancer
#print(lancer)


#4

#lancer = 0
#for i in range(200):
#    for i in range(2):
#        lancer = randint(1, 8) + lancer
#print(lancer)


#5

#liste = [1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 6, 6, 6]
#for i in range(100):
#    print(choice(liste))



#6

#liste = []
#for i in range(1252):
#    liste.append(1)
#for i in range(1309):
#    liste.append(2)
#for i in range(2157):
#    liste.append(3)
#for i in range(1987):
#    liste.append(4)
#for i in range(1123):
#    liste.append(5)
#for i in range(2172):
#    liste.append(6)
#choice(liste)


#7



nbr = int(input("Nombre d'éleves dans la classe : "))
liste = []
a = 0
b = 0

def recherche(cherche):
    for i in range (len(liste)):
        if liste[i] == cherche:
            liste.pop(i)

for i in range(nbr):
    liste.append(nbr)
    nbr -= 1
print(liste)
for i in range(len(liste)//2):
    a = choice(liste)
    recherche(a)
    b = choice(liste)
    recherche(b)
    print("duo : ", a, " et ", b)
if liste != []:
    print("seul : ", liste[0])



#8

#1.a. (6 ; 1)
#b. 1.666...%
#2. 