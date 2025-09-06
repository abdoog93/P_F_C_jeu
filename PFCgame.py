import random

option = ["P", "F", "C"]
score_joueur = 0
score_pc = 0
manches = int(input("Manches : "))

while score_joueur < manches and score_pc < manches:
    choix_joueur = input("Entrer votre choix P/F/C : ").upper()

    choix_pc = random.choice(option)

    print(choix_joueur, "x", choix_pc)

    if choix_joueur == choix_pc:
        print("Egalite")
    elif (choix_joueur == "P" and choix_pc == "C") or \
         (choix_joueur == "F" and choix_pc == "P") or \
         (choix_joueur == "C" and choix_pc == "F"):
        print("Vous avez remporté la manche !")
        score_joueur += 1
    else:
        print("Le PC remporte la manche !")
        score_pc += 1

if score_joueur == manches:
    print("Vous avez GAGNE !")
else:
    print("Le PC a GAGNE")