def creer_tache(titre, statut="A_FAIRE"):
    return {
        "titre": titre,
        "statut": statut
    }


def ajouter_tache(taches, titre):
    taches.append(creer_tache(titre))
    return taches


def cloturer_tache(taches, titre):
    for tache in taches:
        if tache["titre"] == titre:
            tache["statut"] = "TERMINEE"

    return taches


def compter_taches_terminees(taches):
    total = 0

    for tache in taches:
        if tache["statut"] == "TERMINEE":
            total += 1

    return total


def generer_rapport(taches):
    return {
        "total": len(taches),
        "terminees": compter_taches_terminees(taches),
        "a_faire": len(taches) - compter_taches_terminees(taches)
    }
    
def afficher_taches(taches):
 lignes = []
 for index, tache in enumerate(taches, start=1):
  lignes.append(f"{index}. {tache['titre']} - {tache['statut']}")
 return lignes