# test_env.py
print(">>> DEBUG : Env_test lancé")


from API import (
    demarrer_course,
    arreter_course,
    selection_motif_de_drapeaux,
    recuperer_motif_drapeaux,
    drapeaux_a_capturer,
    etat_course,
)

print(">>> DEBUG : Env_test lancé")

import time


def preparer_motif(n_motif=None):
    """
    Optionnel : sélectionne un motif de drapeaux sur le serveur
    et affiche la liste complète des drapeaux du motif.
    """
    if n_motif is not None:
        print(f"→ Sélection du motif #{n_motif}")
        r = selection_motif_de_drapeaux(n_motif)
        print("Réponse motif:", r.status_code)

    print("→ Récupération du motif courant :")
    motif = recuperer_motif_drapeaux()
    print(motif)  # contient "desc" et "markers"
    print()

    if "markers" in motif:
        print("Drapeaux du motif :")
        for m in motif["markers"]:
            mid = m["id"]
            sec = m["s"]
            inner = m["i"]
            print(f" - id={mid}, secteur={sec}, inner={inner}")
    else:
        print("Pas de motif sélectionné.")


def test_liste_drapeaux():
    """
    Récupère la liste actuelle des drapeaux à capturer via /api/list
    et l'affiche dans l'ordre donné par le serveur.
    """
    print("→ Récupération de la liste des drapeaux à capturer (/api/list)")
    markers = drapeaux_a_capturer()
    print("Réponse /api/list :", markers)
    print()

    if not markers:
        print("Aucun drapeau demandé pour l'instant (liste vide).")
        return

    print("Drapeaux à capturer (dans l'ordre donné par le serveur) :")
    for i, mid in enumerate(markers):
        print(f"  {i+1}. id = {mid}")


def test_cycle_complet(n_motif=None):
    """
    Exemple de scénario de test :
      - (optionnel) sélection d'un motif
      - démarrage de course (en mode test)
      - récupération des drapeaux à capturer
      - affichage de l'état de course
    """

    print("=== Préparation de l'environnement de test ===")
    if n_motif is not None:
        preparer_motif(n_motif)
    else:
        print("Pas de motif spécifique sélectionné.")
        print()

    print("→ Démarrage de la course (mode test) :")
    r = demarrer_course()
    print("Code retour /api/start :", r.status_code)
    print()

    # Petite pause pour laisser le serveur s'initialiser
    time.sleep(1)

    test_liste_drapeaux()

    print("\n→ État de la course :")
    etat = etat_course()
    print(etat)

    print("\n→ Arrêt de la course (test) :")
    r = arreter_course()
    print("Code retour /api/stop :", r.status_code)


if __name__ == "__main__":
    # Exemple : motif 1 (à adapter selon ce qui est configuré sur l'interface web)
    test_motif = None  # ou 1, 2, 3...
    test_cycle_complet(test_motif)