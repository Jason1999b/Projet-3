# Projet Python

import random

Nombre = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Valet", "Dame", "Roi", "As"]
Couleur = ["Coeur", "Carreau", "Trefle", "Pique"]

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