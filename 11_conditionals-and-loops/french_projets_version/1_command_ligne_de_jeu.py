# Demander le nom du joueur
nom = input("Quel est ton nom, aventurier ? ")

# Accueillir le joueur
print(f"Bienvenue, {nom}, dans le donjon mystique !")

# Initialiser les variables
a_epee = False  # Le joueur n'a pas encore l'épée

# Premier choix : porte gauche ou droite
porte = input("Tu vois deux portes devant toi. Choisis 'gauche' ou 'droite' : ").lower()

# Si le joueur choisit la porte de gauche
if porte == "gauche":
    print("Tu entres dans une pièce vide.")
    action = input("Souhaites-tu regarder autour de toi ? (oui/non) : ").lower()
    if action == "oui":
        print("Tu trouves une épée brillante posée au sol.")
        prendre = input("Veux-tu la prendre ? (oui/non) : ").lower()
        if prendre == "oui":
            a_epee = True
            print("Tu prends l'épée. Elle semble puissante.")
        else:
            print("Tu laisses l'épée derrière toi.")
    else:
        print("Tu ignores les environs et restes immobile.")

    # Retour à la pièce principale
    print("Tu retournes dans la pièce principale et ouvres la porte de droite.")
    porte = "droite"

# Si le joueur choisit la porte de droite (ou y revient)
if porte == "droite":
    print("Un dragon gigantesque apparaît devant toi !")
    combat = input("Souhaites-tu le combattre ? (oui/non) : ").lower()
    if combat == "oui":
        if a_epee:
            print("Grâce à ton épée, tu vaincs le dragon ! Victoire !")
        else:
            print("Tu n’as aucune arme... Le dragon te mange. Fin du jeu.")
    else:
        print("Tu fuis le dragon et quittes le donjon. Jeu terminé.")
