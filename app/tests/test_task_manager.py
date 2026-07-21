from app.task_manager import (
    ajouter_tache,
    afficher_taches,
    cloturer_tache,
    compter_taches_terminees,
    generer_rapport,
)


def test_ajouter_tache():
    taches = []
    ajouter_tache(taches, "Créer un test")
    assert len(taches) == 1
    assert taches[0]["titre"] == "Créer un test"

    def test_creer_tache():
        taches = []
        ajouter_tache(taches, "Préparer le dépôt GitLab")

        assert taches[0]["statut"] == "A_FAIRE"


def test_cloturer_tache():
    taches = []

    ajouter_tache(taches, "Créer le pipeline")
    cloturer_tache(taches, "Créer le pipeline")

    assert taches[0]["statut"] == "TERMINEE"


def test_compter_taches_terminees():
    taches = []

    ajouter_tache(taches, "Tâche 1")
    ajouter_tache(taches, "Tâche 2")

    cloturer_tache(taches, "Tâche 1")

    assert compter_taches_terminees(taches) == 1


def test_generer_rapport():
    taches = []

    ajouter_tache(taches, "Tâche 1")
    ajouter_tache(taches, "Tâche 2")

    cloturer_tache(taches, "Tâche 1")

    rapport = generer_rapport(taches)

    assert rapport["total"] == 2
    assert rapport["terminees"] == 1
    assert rapport["a_faire"] == 1


def test_afficher_taches():
    taches = []

    ajouter_tache(taches, "Documenter le projet")

    lignes = afficher_taches(taches)

    assert lignes == ["1. Documenter le projet - A_FAIRE"]
