from random import *

# ===== Exercice 1 =====
for i in range(100):
    print(randint(1, 6))

# ===== Exercice 2 =====
lancer = 0
for i in range(3):
    lancer = lancer + randint(1, 6)
print(lancer)

# ===== Exercice 3 =====
for jet in range(50):
    lancer = 0
    for de in range(3):
        lancer = lancer + randint(1, 6)
    print(lancer)

# ===== Exercice 4 =====
for jet in range(200):
    lancer = 0
    for de in range(2):
        lancer = lancer + randint(1, 8)
    print(lancer)

# ===== Exercice 5 =====
# 1 : 2 cases sur 20 (10 %), 2 à 5 : 3 cases (15 %), 6 : 6 cases (30 %)
liste = [1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 6, 6, 6]
for i in range(100):
    print(choice(liste))

# ===== Exercice 6 =====
liste = []
for face, effectif in [(1, 1252), (2, 1309), (3, 2157), (4, 1987), (5, 1123), (6, 2172)]:
    for i in range(effectif):
        liste.append(face)
print(choice(liste))

# ===== Exercice 7 =====
def groupes(nbr):
    eleves = list(range(1, nbr + 1))
    shuffle(eleves)
    for i in range(0, nbr - 1, 2):
        print("duo :", eleves[i], "et", eleves[i + 1])
    if nbr % 2 == 1:
        print("seul :", eleves[-1])

groupes(25)

# ===== Exercice 8 =====
def de_urne():
    d = randint(1, 6)
    if d == 6:
        u = randint(1, 10)
    else:
        u = randint(1, 20)
    if u == 1:
        return "Le joueur a gagné"
    else:
        return "Le joueur a perdu"

print(de_urne())

# ===== Exercice 9 =====
def affichage():
    return [randint(1, 9), randint(0, 9), randint(0, 9)]

def gain(partie):
    mise = 1
    if partie[0] == partie[1] == partie[2]:
        return mise * 50
    elif partie[0] + 1 == partie[1] and partie[1] + 1 == partie[2]:
        return mise * 20
    else:
        return 0

def gain_moyen(n):
    gain_total = 0
    for i in range(n):
        gain_total = gain_total + gain(affichage())
    return gain_total / n

print(affichage())
print(gain([3, 3, 3]), gain([4, 5, 6]), gain([1, 2, 4]))
print(gain_moyen(100000))

# ===== Exercice 10 =====
N = 1000
C = 0
for i in range(N):
    x = random()
    y = random()
    if x**2 + y**2 < 1:
        C = C + 1
print(C / N)

# ===== Exercice 10 g =====
N = 100000
C = 0
for i in range(N):
    x = random()
    y = random()
    if x**2 + y**2 < 1:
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
    lettres = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
               'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    resultat = []
    for lettre in lettres:
        resultat.append(compte(lettre, texte) / len(texte))
    return resultat

print(frequences('abcb'))

# ===== Exercice 11 C =====
import matplotlib.pyplot as plt

texte = 'Le hasard en informatique est simule par un programme'

lettres = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
           'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
X = list(range(26))
Y = frequences(texte)
plt.bar(X, Y, tick_label=lettres)
plt.show()
