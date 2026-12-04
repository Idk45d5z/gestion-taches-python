
taches = []


def statut(tache):
    return "Terminée" if tache["terminee"] else "À faire"


def demander_numero(message):
    """Retourne l'index (0, 1, ...) de la tâche choisie, ou None si invalide."""
    if not taches:
        print("Aucune tâche.")
        return None
    afficher_taches()
    saisie = input(message).strip()
    if not saisie.isdigit() or not 1 <= int(saisie) <= len(taches):
        print("Aucune tâche avec ce numéro.")
        return None
    return int(saisie) - 1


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
        print(f"{i}. {tache['titre']} [{statut(tache)}]")


def rechercher_tache():
    mot_cle = input("Mot-clé à rechercher : ").strip().lower()
    resultats = [t for t in taches if mot_cle in t["titre"].lower()]
    if not resultats:
        print("Aucune tâche correspondante.")
        return
    print("\n=== Résultats de recherche ===")
    for i, tache in enumerate(resultats, start=1):
        print(f"{i}. {tache['titre']} [{statut(tache)}]")


def modifier_tache():
    index = demander_numero("Numéro de la tâche à modifier : ")
    if index is None:
        return
    nouveau_titre = input("Nouveau titre : ").strip()
    if not nouveau_titre:
        print("Titre vide, modification annulée.")
        return
    taches[index]["titre"] = nouveau_titre
    print("Tâche modifiée !")


def supprimer_tache():
    index = demander_numero("Numéro de la tâche à supprimer : ")
    if index is None:
