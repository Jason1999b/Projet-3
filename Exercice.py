# Les bases du Python

    # print("Hello World")
    # print("Hey bien salut à tous")

# Creer une liste

# Admin = ["Noe", "Gauthier", "Mohamed", "Jason"]
# print(Admin)
# print(Admin [0])
# print(Admin[len(Admin) - 1])

# Modifier un element de la liste

# print(Admin)

# Admin[0] = "Eliott"
# Admin.insert(2, "Noe")
# Admin[1:2] = ["Jason" , "Robin"]

# Ajouter un element à la liste

# Admin.append("Maxime")
# Admin.extend(["Axel", "Jawad"])

# supprimer les elements de la liste

# del Admin[1]
# Admin.pop(1)
# Admin.remove("Noe")
# Admin.clear()
# print(Admin)

# Module = Statistiques

# from statistics import mean
# from random import shuffle

# Notes = [8, 12, 10, 9, 4, 20, 14, 3]
# print(Notes)
# print(Notes[0])
# shuffle(Notes)
# print(Notes)


# result = mean(Notes)

# print("La moyenne de l'eleve est de : {}".format(result))


# majeur = 12
# mineur = 7
# popcorn = 5
# food1 = "oui"
# food2 = "non"

# age = int(input("Veuillez rentrer votre age : "))
# if age < 18 :
  #  print("vous êtes mineur donc vous devez payer " + str(mineur) + "euros")

# else:
  # age >= 18 
  # print("Vous êtes majeur donc vous devez payer " + str(majeur) + "euros")
    
# Food = str(input("Souhaitez vous acheter du popcorn : "))
# if Food == food1 :
  # result = mineur + popcorn
  #  print("Vous devez payer un total de : " + str(result))

# else :
# Food == food2
   # result = majeur or mineur
   # print("Vous devez payer un total de : " + str(result))


# Exercices sur les variables
    
    # valeur = int(input("Combien de monnaie avais vous dans votre porte monnaie : "))
    # produit = 50
    # result = (valeur - produit)
    # print("Après achat du produit il vous reste : " + str(result))


# Les variables en Python

    # note1 = int(input("Entrer la première note : "))
    # note2 = int(input("Entrer la deuxième note : "))
    # note3 = int(input("Entrer la troisième note : "))
    # result = (note1 + note2 + note3) / 3
    # print("La moyenne des trois notes est :"+ str(result))


    # username = "Jason"
    # Age = 26
    # Age = 27
    # Age = Age * Age
    # print("Salut " + username + ", vous avez " + str(Age) + "ans")

# Les listes en Python

#import random

# Générateur de phrases
# chaine = input("Entrez une chaîne de mots séparés par / : ")

# Transformer la chaîne en liste
# liste_mots = chaine.split("/")

# Mélanger la liste
# random.shuffle(liste_mots)

# Afficher selon le nombre d'éléments
# if len(liste_mots) < 10:
  #  print(" ".join(liste_mots[:2]))
#else:
 #   print(" ".join(liste_mots[-3:]))


# import random

# Jeu du juste prix
# nombre_mystere = random.randint(1, 1000)
# jeu_fini = False

# while not jeu_fini:
  #  prix = int(input("Entrer un prix : "))
    
   # if prix == nombre_mystere:
    #    print("C'est gagné !")
     #   jeu_fini = True
   # elif prix < nombre_mystere:
    #    print("C'est plus")
  #  else:
  #      print("C'est moins")

# Les fonctions en Python

# def get_vowels_numbers(mot):
#     compteur = 0
#     voyelles = "aeiouyAEIOUY"
    
#     for lettre in mot:
#         if lettre in voyelles:
#             compteur += 1
    
#     return compteur