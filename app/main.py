from app.task_manager import ajouter_tache, cloturer_tache, generer_rapport


def main():
    taches = []
    ajouter_tache(taches, "Préparer le dépôt GitLab")
    ajouter_tache(taches, "Créer le pipeline CI")
    cloturer_tache(taches, "Préparer le dépôt GitLab")
    rapport = generer_rapport(taches)
    print("Rapport TaskFlow")
    print(f"Total : {rapport['total']}")
    print(f"Terminées : {rapport['terminees']}")
    print(f"À faire : {rapport['a_faire']}")


if __name__ == "__main__":
    main()
