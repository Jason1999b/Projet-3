# Projet Python

import random

Nombre = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Valet", "Dame", "Roi", "As"]
Couleur = ["Coeur", "Carreau", "Trefle", "Pique"]
dictionnaire = {
    "Carte haute": 1,
    "Paire": 2,
    "Deux paires": 3,
    "Brelan": 4,
    "Quinte": 5,
    "Couleur": 6,
    "Full": 7,
    "Carre": 8,
    "Quinte flush": 9,
    "Quinte flush royale": 10,
}

def creer_paquet():
    paquet = []
    for famille in Couleur:
        for nb in Nombre:
            paquet.append(f"{nb} de {famille}")
    random.shuffle(paquet)
    return paquet

paquet = creer_paquet()

def montrer_cartes(joueur):
    for carte in joueur:
        print(carte)


def piocher_carte(joueur, paquet):
    if len(paquet) > 0:
        carte = paquet.pop(0)
        joueur.append(carte)
        return carte
    else:
        return None


def defausser_carte(joueur, carte):
    if carte in joueur:
        joueur.remove(carte)
        return True
    else:
        return False

def distribuer_cartes(paquet):
    joueur = paquet[:5]
    adversaire = paquet[5:10]
    paquet = paquet[10:]
    return paquet, joueur, adversaire


def recuperer_valeurs(main):
    valeurs = []
    for carte in main:
        morceaux = carte.split(" de ")
        valeurs.append(morceaux[0])
    return valeurs


def recuperer_couleurs(main):
    couleurs = []
    for carte in main:
        morceaux = carte.split(" de ")
        couleurs.append(morceaux[1])
    return couleurs


def compter_valeurs(valeurs):
    compteurs = []
    for v in valeurs:
        compteurs.append(valeurs.count(v))
    return compteurs


def une_suite(valeurs):
    positions = []
    for v in valeurs:
        positions.append(Nombre.index(v))
    positions.sort()

    for i in range(4):
        if positions[i + 1] != positions[i] + 1:
            return False
    return True

def evaluer(main):
    valeurs = recuperer_valeurs(main)
    couleurs = recuperer_couleurs(main)
    compteurs = compter_valeurs(valeurs)

    meme_couleur = couleurs.count(couleurs[0]) == 5
    suite = une_suite(valeurs)
    if suite and meme_couleur and "10" in valeurs and "As" in valeurs:
        return "Quinte flush royale"
    elif suite and meme_couleur:
        return "Quinte flush"
    elif compteurs.count(4) == 4:
        return "Carre"
    elif compteurs.count(3) == 3 and compteurs.count(2) == 2:
        return "Full"
    elif meme_couleur:
        return "Couleur"
    elif suite:
        return "Quinte"
    elif compteurs.count(3) == 3:
        return "Brelan"
    elif compteurs.count(2) == 4:
        return "Deux paires"
    elif compteurs.count(2) == 2:
        return "Paire"
    else:
        return "Carte haute"

def resultat(main):
    combinaison = evaluer(main)
    return dictionnaire[combinaison]