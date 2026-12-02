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



#nbr = int(input("Nombre d'éleves dans la classe : "))
#liste = []
#a = 0
#b = 0

#def recherche(cherche):
#    for i in range (len(liste)):
#        if liste[i] == cherche:
#            liste.pop(i)

#for i in range(nbr):
#    liste.append(nbr)
#    nbr -= 1
#print(liste)
#for i in range(len(liste)//2):
#    a = choice(liste)
#    recherche(a)
#    b = choice(liste)
#    recherche(b)
#    print("duo : ", a, " et ", b)
#if liste != []:
#    print("seul : ", liste[0])



#8

#1.a. (6 ; 1)
#b. 1.666...%
#2. 




#9

def affichage():
    partie = [randint(1, 9), randint(0, 9), randint(0, 9)]
    return partie 

def gain(mise):
    gain = 0
    partie = affichage()
    if partie[0] + 1 == partie[1]:
        if partie[1] + 1 == partie[2]:
            gain = mise * 20
    elif partie[0] == partie[1] == partie[2]:
        gain = mise * 50
    return "gain = ", gain

def gain_moyen(n, mise):
    gain_total = 0
    for i in range(n):
        gain_total = gain_total + gain(mise)
    gain_moyen = gain_total / n
    return "gain moyen = ", gain_moyen

gain(1)
gain_moyen(5, 1)

#10

#11

def compte(lettre, texte):
    compteur = 0
    for L in texte.lower():
        if lettre == texte[L]:
            compteur = compteur + 1
    return compteur

def frequences(texte):
    tableau = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    for element in tableau: