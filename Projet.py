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

def annoncer_gagnant(joueur, adversaire):
    score_joueur = resultat(joueur)
    score_adversaire = resultat(adversaire)

    if score_joueur > score_adversaire:
        print("Tu as gagné !")
    elif score_joueur < score_adversaire:
        print("L'adversaire a gagné !")
    else:
        print("Égalité !")

def echanger_cartes(joueur, paquet):
    nb_echanges = 0
    fini = False

    while not fini and nb_echanges < 3:
        print("Tes cartes :")
        numero = 1
        for carte in joueur:
            print(str(numero) + " - " + carte)
            numero += 1

        choix = int(input("Numéro de la carte à échanger (1 à 5), ou 0 pour garder ta main : "))

        if choix == 0:
            fini = True
        elif choix < 1 or choix > 5:
            print("Numéro invalide.")
        else:
            carte_a_jeter = joueur[choix - 1]
            if defausser_carte(joueur, carte_a_jeter):
                nouvelle_carte = piocher_carte(joueur, paquet)
                print("Tu as jeté : " + carte_a_jeter)
                print("Tu as pioché : " + nouvelle_carte)
                nb_echanges += 1
    print("="*50)

jeu_fini = False

while not jeu_fini:
    paquet = creer_paquet()
    paquet, joueur, adversaire = distribuer_cartes(paquet)
    
    echanger_cartes(joueur, paquet)

    print("Tes cartes finales :")
    montrer_cartes(joueur)
    print("Tu as : " + evaluer(joueur))
    print("="*50)

    print("Cartes de l'adversaire :")
    montrer_cartes(adversaire)
    print("Il a : " + evaluer(adversaire))
    print("="*50)

    annoncer_gagnant(joueur, adversaire)

    reponse = input("Rejouer ? (oui/non) : ")
    if reponse != "oui":
        jeu_fini = True