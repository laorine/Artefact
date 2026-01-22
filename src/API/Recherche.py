from API.API import *
import time

def recherche_drapeau():
    """
    Balaye à 360° pour chercher un drapeau.
    Renvoie : None
    """
    
    print("Début de la recherche de drapeaux")
    for i in range(36):
        drapeau = drapeau_en_vue()  # à coder (La caméra détecte-t-elle un drapeau : renvoie un booléen)

        if drapeau:  # un drapeau en vue mousaillon
            print(f"Drapeau repéré après {i*10}° de rotation !")
        
        time.sleep(1)       
        tourne(10)  



