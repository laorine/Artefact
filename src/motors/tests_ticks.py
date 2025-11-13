#! /usr/bin/env python3

import controller
import time
import deplacements # On l'importe juste pour la constante

# Vitesse pour le test. Plus c'est lent, plus vous serez précis.
# Votre VITESSE_TICKS est de 1000, essayons avec la moitié.
VITESSE_TEST = 500 

print("--- Outil de Calibration : Ticks par Révolution ---")
print(f"Valeur théorique attendue : {deplacements.Deplacements.NB_TICKS_PAR_TOUR} ticks")
print("---------------------------------------------------\n")

# 1. Initialiser le contrôleur
try:
    c = controller.Controller()
    c.set_motor_shutdown_timeout(10) # Sécurité
    c.standby()
    print("Contrôleur initialisé.")
except Exception as e:
    print(f"ERREUR: Impossible d'initialiser le contrôleur. {e}")
    exit(1)

try:
    # --- TEST DE LA ROUE GAUCHE ---
    print("\n--- TEST ROUE GAUCHE ---")
    print("1. Mettez une marque (ex: scotch) sur la roue GAUCHE.")
    print("2. Alignez cette marque en haut (ou sur un repère facile à voir).")
    input("Appuyez sur 'Entrée' pour démarrer le moteur GAUCHE...")

    # Crée le point de référence pour les encodeurs
    rel_gauche = c.new_relative()
    
    # Fait tourner la roue GAUCHE, mais pas la droite
    c.set_motor_speed(VITESSE_TEST, 0)

    print("\nLa roue GAUCHE tourne...")
    input("Appuyez sur 'Entrée' EXACTEMENT quand la marque a fait UN TOUR COMPLET.")

    # Arrête les moteurs
    c.standby()
    time.sleep(0.1) # Petite pause pour être sûr que la commande est reçue

    # Lit le nombre de ticks écoulés
    (ticks_g, ticks_d) = c.get_relative_encoder_ticks(rel_gauche)

    print(f"\n--- RÉSULTAT GAUCHE: {ticks_g} ticks ---")
    if abs(ticks_d) > 10:
        print(f"Attention: La roue droite a tourné parasite : {ticks_d} ticks")

    # --- TEST DE LA ROUE DROITE ---
    print("\n--- TEST ROUE DROITE ---")
    print("1. Mettez une marque sur la roue DROITE.")
    print("2. Alignez cette marque en haut.")
    input("Appuyez sur 'Entrée' pour démarrer le moteur DROIT...")

    rel_droite = c.new_relative()
    
    # Fait tourner la roue DROITE, mais pas la gauche
    c.set_motor_speed(0, VITESSE_TEST)

    print("\nLa roue DROITE tourne...")
    input("Appuyez sur 'Entrée' EXACTEMENT quand la marque a fait UN TOUR COMPLET.")

    c.standby()
    time.sleep(0.1)
    
    (ticks_g, ticks_d) = c.get_relative_encoder_ticks(rel_droite)

    print(f"\n--- RÉSULTAT DROITE: {ticks_d} ticks ---")
    if abs(ticks_g) > 10:
        print(f"Attention: La roue gauche a tourné parasite : {ticks_g} ticks")

    print("\n--- Test Terminé ---")
    print("Notez ces valeurs. Si elles sont très différentes de 960,")
    print("vous devriez mettre à jour NB_TICKS_PAR_TOUR dans deplacements.py")

except KeyboardInterrupt:
    print("\nTest arrêté manuellement.")
finally:
    # S'assure que les moteurs sont arrêtés quoi qu'il arrive
    c.standby()
    print("Moteurs arrêtés.")