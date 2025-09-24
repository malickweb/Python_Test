# Projet Tuto : Gestionnaire de tâches (To-Do List) en console

def charger_taches(fichier="taches.txt"):
    try:
        with open(fichier, "r", encoding="utf-8") as f:
            return [ligne.strip() for ligne in f.readlines()]
    except FileNotFoundError:
        return []

def sauvegarder_taches(taches, fichier="taches.txt"):
    with open(fichier, "w", encoding="utf-8") as f:
        for tache in taches:
            f.write(tache + "\n")

def afficher_taches(taches):
    if not taches:
        print("Aucune tâche à afficher.")
    else:
        print("\nListe des tâches :")
        for i, tache in enumerate(taches, 1):
            print(f"{i}. {tache}")

def ajouter_tache(taches):
    tache = input("Entrez la nouvelle tâche : ").strip()
    if tache:
        taches.append(tache)
        print("Tâche ajoutée !")
    else:
        print("Tâche vide non ajoutée.")

def supprimer_tache(taches):
    afficher_taches(taches)
    if taches:
        try:
            idx = int(input("Numéro de la tâche à supprimer : "))
            if 1 <= idx <= len(taches):
                taches.pop(idx - 1)
                print("Tâche supprimée !")
            else:
                print("Numéro invalide.")
        except ValueError:
            print("Entrée non valide.")

def menu():
    taches = charger_taches()
    while True:
        print("\n--- Menu ---")
        print("1. Afficher les tâches")
        print("2. Ajouter une tâche")
        print("3. Supprimer une tâche")
        print("4. Quitter")
        choix = input("Votre choix : ")
        if choix == "1":
            afficher_taches(taches)
        elif choix == "2":
            ajouter_tache(taches)
            sauvegarder_taches(taches)
        elif choix == "3":
            supprimer_tache(taches)
            sauvegarder_taches(taches)
        elif choix == "4":
            sauvegarder_taches(taches)
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")

if __name__ == "__main__":
    menu()
