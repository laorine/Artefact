def mise_a_jour_etat():
    (XVAL, YVAL, ANGLE) = get_position() # à coder pour le moteur
    maj_position(XVAL, YVAL, ANGLE)
    consommation = get_consommation() #récupère la dépense énergétique
    envoie_consommation(consommation) #envoie la consommation à la page Web pour affichage jolie