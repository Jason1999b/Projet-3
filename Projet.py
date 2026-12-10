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
    print("Cartes du joueur :", joueur)
    print("Cartes de l'adversaire :", adversaire)
    print("Paquet restant :", paquet)
    return paquet, joueur, adversaire

distribuer_cartes(paquet)