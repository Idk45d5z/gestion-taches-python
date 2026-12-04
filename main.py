taches = []


def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()
    if not titre:
        print("Titre vide, tâche non ajoutée.")
        return
    taches.append({"titre": titre, "terminee": False})
    print("Tâche ajoutée !")


def afficher_taches():
    if not taches:
        print("Aucune tâche enregistrée.")
        return
    print("\n=== Liste des tâches ===")
    for i, tache in enumerate(taches, start=1):
        statut = "Terminée" if tache.get("terminee") else "En cours"
        print(f"{i}. {tache['titre']} [{statut}]")


def rechercher_tache():
    mot_cle = input("Mot-clé à rechercher : ").strip().lower()
    resultats = [t for t in taches if mot_cle in t["titre"].lower()]
    if not resultats:
        print("Aucune tâche correspondante.")
        return
    print("\n=== Résultats de recherche ===")
    for i, tache in enumerate(resultats, start=1):
        statut = "Terminée" if tache.get("terminee") else "En cours"
        print(f"{i}. {tache['titre']} [{statut}]")


def menu():
    while True:
        print("\n=== GESTION DES TACHES V1 ===")
        print("1. Ajouter")
        print("2. Afficher")
        print("3. Rechercher")
        print("4. Quitter")
        choix = input("Choix : ").strip()
        if choix == "1":
            ajouter_tache()
        elif choix == "2":
            afficher_taches()
        elif choix == "3":
            rechercher_tache()
        elif choix == "4":
            print("Fermeture du programme.")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    menu()
