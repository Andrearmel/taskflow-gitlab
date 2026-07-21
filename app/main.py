from app.task_manager import (
    ajouter_tache,
    cloturer_tache,
    generer_rapport,
    afficher_taches
)


def main():
    taches = []

    ajouter_tache(taches, "Préparer le dépôt GitLab")
    ajouter_tache(taches, "Créer le pipeline CI")

    cloturer_tache(taches, "Préparer le dépôt GitLab")

    print("Liste des tâches")

    for ligne in afficher_taches(taches):
        print(ligne)

    rapport = generer_rapport(taches)

    print("\nRapport TaskFlow")
    print(f"Total : {rapport['total']}")
    print(f"Terminées : {rapport['terminees']}")
    print(f"À faire : {rapport['a_faire']}")


if __name__ == "__main__":
    main()