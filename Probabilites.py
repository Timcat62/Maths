from random import *

# ===== Exercice 1 =====
for i in range(100):
    print(randint(1, 6))

# ===== Exercice 2 =====
total = 0
for i in range(3):
    total = total + randint(1, 6)
print(total)

# ===== Exercice 3 =====
for i in range(50):
    total = 0
    for j in range(3):
        total = total + randint(1, 6)
    print(total)

# ===== Exercice 4 =====
for i in range(200):
    total = 0
    for j in range(2):
        total = total + randint(1, 8)
    print(total)

# ===== Exercice 5 =====
liste = [1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 6, 6, 6]
for i in range(100):
    print(choice(liste))

# ===== Exercice 6 =====
liste = []
for i in range(1252):
    liste.append(1)
for i in range(1309):
    liste.append(2)
for i in range(2157):
    liste.append(3)
for i in range(1987):
    liste.append(4)
for i in range(1123):
    liste.append(5)
for i in range(2172):
    liste.append(6)
print(choice(liste))

# ===== Exercice 7 =====
nbr = 25
liste = []
for i in range(1, nbr + 1):
    liste.append(i)
while len(liste) > 1:
    a = choice(liste)
    liste.remove(a)
    b = choice(liste)
    liste.remove(b)
    print("duo :", a, "et", b)
if len(liste) == 1:
    print("seul :", liste[0])

# ===== Exercice 8 =====
def de_urne():
    d = randint(1, 6)
    if d == 6:
        u = randint(1, 10)
    else:
        u = randint(1, 20)
    if u == 1:
        print("Le joueur a gagné")
    else:
        print("Le joueur a perdu")

de_urne()

# ===== Exercice 9 =====
def affichage():
    partie = [randint(1, 9), randint(0, 9), randint(0, 9)]
    return partie

def gain(partie):
    if partie[0] == partie[1] and partie[1] == partie[2]:
        return 50
    elif partie[0] + 1 == partie[1] and partie[1] + 1 == partie[2]:
        return 20
    else:
        return 0

def gain_moyen(n):
    total = 0
    for i in range(n):
        partie = affichage()
        total = total + gain(partie)
    return total / n

print(affichage())
print(gain([3, 3, 3]), gain([4, 5, 6]), gain([1, 2, 4]))
print(gain_moyen(10000))

# ===== Exercice 10 =====
N = 1000
C = 0
for i in range(N):
    x = random()
    y = random()
    if x * x + y * y < 1:
        C = C + 1
print(C / N)

# ===== Exercice 10 g =====
N = 100000
C = 0
for i in range(N):
    x = random()
    y = random()
    if x * x + y * y < 1:
        C = C + 1
print(4 * C / N)

# ===== Exercice 11 A =====
def compte(lettre, texte):
    compteur = 0
    for L in texte.lower():
        if L == lettre:
            compteur = compteur + 1
    return compteur

print(compte('e', "Ceci est un exemple"))

# ===== Exercice 11 B =====
def frequences(texte):
    tableau = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    liste = []
    for element in tableau:
        liste.append(compte(element, texte) / len(texte))
    return liste

print(frequences('abcb'))

# ===== Exercice 11 C =====
import matplotlib.pyplot as plt

texte = 'Le hasard en informatique est simule par un programme'

lettres = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
X = list(range(26))
Y = frequences(texte)
plt.bar(X, Y, tick_label=lettres)
plt.show()


# ############ SUITE ############

# ===== Suite 1 - Chevalier de Méré =====
def lancerDe():
    return randint(1, 6)

def le_joueurA_gagne():
    nombre_de_lancers = 0
    six = False
    while nombre_de_lancers < 4 and six == False:
        D = lancerDe()
        nombre_de_lancers = nombre_de_lancers + 1
        if D == 6:
            six = True
    if six == False:
        print("le joueur A a gagné")
    else:
        print("la banque a gagné")

le_joueurA_gagne()

# ===== Suite 2 - Fréquence de gain =====
def joueurA_gagne():
    nombre_de_lancers = 0
    six = False
    while nombre_de_lancers < 4 and six == False:
        D = lancerDe()
        nombre_de_lancers = nombre_de_lancers + 1
        if D == 6:
            six = True
    return six == False

def frequence_gain():
    victoires = 0
    for i in range(5000):
        if joueurA_gagne() == True:
            victoires = victoires + 1
    return victoires / 5000

print(frequence_gain())

# ===== Suite 3 - Course aléatoire (une partie) =====
def course():
    case_tortue = 0
    gagnant = ""
    while gagnant == "":
        D = lancerDe()
        if D == 6:
            gagnant = "lièvre"
        else:
            case_tortue = case_tortue + 1
            if case_tortue == 6:
                gagnant = "tortue"
    return gagnant

print(course())

# ===== Suite 3 - Course aléatoire (1000 parties) =====
def course_1000():
    lievre = 0
    tortue = 0
    for i in range(1000):
        if course() == "lièvre":
            lievre = lievre + 1
        else:
            tortue = tortue + 1
    print("lièvre :", lievre / 1000)
    print("tortue :", tortue / 1000)

course_1000()
