#! /usr/bin/env python3

import controller
import time

def run_calibration():
    print("--- Outil de Calibration : Ticks par Révolution ---")
    print(f"Valeur théorique attendue : {1188} ticks")
    print("---------------------------------------------------\n")

    vitesse_str = input(f"Entrez la vitesse de test (défaut {50}) : ")
    if not vitesse_str:
        VITESSE_TEST = 50
    else:
        VITESSE_TEST = int(vitesse_str)
    print(f"Utilisation de la vitesse : {VITESSE_TEST}")

    try:
        print("coucou1")
        c = controller.Controller()
        print("coucou2")
        c.set_motor_shutdown_timeout(20) 
        print("coucou3")
        c.standby()
        print("Contrôleur initialisé.")
    except Exception as e:
        print(f"ERREUR: Impossible d'initialiser le contrôleur. {e}")
        exit(1)

    try:
        #GAUCHE
        print("\n--- TEST ROUE GAUCHE ---")
        input("Appuyez sur 'Entrée' pour démarrer le moteur GAUCHE...")

        rel_gauche = c.new_relative()
        c.set_motor_speed(VITESSE_TEST, 0)

        print("\nLa roue GAUCHE tourne...")
        input("Appuyez sur 'Entrée' EXACTEMENT quand la marque a fait UN TOUR COMPLET.")

        c.standby()
        time.sleep(3) 

        (ticks_g, ticks_d) = c.get_relative_encoder_ticks(rel_gauche)
        print(f"\n--- RÉSULTAT GAUCHE: {ticks_g} ticks ---")
        if abs(ticks_d) > 10:
            print(f"Attention: La roue droite a tourné parasite : {ticks_d} ticks")

        #DROITE
        print("\n--- TEST ROUE DROITE ---")
        input("Appuyez sur 'Entrée' pour démarrer le moteur DROIT...")

        rel_droite = c.new_relative()
        c.set_motor_speed(0, VITESSE_TEST)

        print("\nLa roue DROITE tourne...")
        input("Appuyez sur 'Entrée' EXACTEMENT quand la marque a fait UN TOUR COMPLET.")

        c.standby()
        time.sleep(0.1)
        
        (ticks_g, ticks_d) = c.get_relative_encoder_ticks(rel_droite)
        print(f"\n--- RÉSULTAT DROITE: {ticks_d} ticks ---")
        if abs(ticks_g) > 10:
            print(f"Attention: La roue gauche a tourné parasite : {ticks_g} ticks")

        #AVANCE
        print("\n--- TEST AVANCE ---")
        input("Appuyez sur 'Entrée' pour démarrer les moteurs...")
        rel = c.new_relative()
        c.set_motor_speed(VITESSE_TEST, VITESSE_TEST)
        print("\nLes roues tournent...")
        input("Appuyez sur 'Entrée' pour arreter")
        c.standby()
        time.sleep(3) 
        (ticks_g, ticks_d) = c.get_relative_encoder_ticks(rel)
        print(f"nb ticks gauche : {ticks_g}, nb ticks droite : {ticks_d}")

        #RECULE
        print("\n--- TEST RECULE ---")
        input("Appuyez sur 'Entrée' pour démarrer les moteurs...")
        rel = c.new_relative()
        c.set_motor_speed(-VITESSE_TEST, -VITESSE_TEST)
        print("\nLes roues tournent...")
        input("Appuyez sur 'Entrée' pour arreter")
        c.standby()
        time.sleep(3) 
        (ticks_g, ticks_d) = c.get_relative_encoder_ticks(rel)
        print(f"nb ticks gauche : {ticks_g}, nb ticks droite : {ticks_d}")

        #TOURNE A DROITE
        print("\n--- TEST TOURNE A DROITE ---")
        input("Appuyez sur 'Entrée' pour démarrer les moteurs...")
        rel = c.new_relative()
        c.set_motor_speed(VITESSE_TEST, -VITESSE_TEST)
        print("\nLes roues tournent...")
        input("Appuyez sur 'Entrée' pour arreter")
        c.standby()
        time.sleep(3) 
        (ticks_g, ticks_d) = c.get_relative_encoder_ticks(rel)
        print(f"nb ticks gauche : {ticks_g}, nb ticks droite : {ticks_d}")

        #TOURNE A GAUCHE
        print("\n--- TEST TOURNE A GAUCHE ---")
        input("Appuyez sur 'Entrée' pour démarrer les moteurs...")
        rel = c.new_relative()
        c.set_motor_speed(-VITESSE_TEST, VITESSE_TEST)
        print("\nLes roues tournent...")
        input("Appuyez sur 'Entrée' pour arreter")
        c.standby()
        time.sleep(3) 
        (ticks_g, ticks_d) = c.get_relative_encoder_ticks(rel)
        print(f"nb ticks gauche : {ticks_g}, nb ticks droite : {ticks_d}")

        print("\n--- Test Terminé ---")

    except KeyboardInterrupt:
        print("\nTest arrêté manuellement.")
    finally:
        # S'assure que les moteurs sont arrêtés quoi qu'il arrive
        c.standby()
        print("Moteurs arrêtés.")


if __name__ == "__main__":
    run_calibration()