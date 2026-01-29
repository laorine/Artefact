import requests

class ClientReseau:
    def __init__(self, group_id, base_url="http://proj103.r2.enst.fr"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.group_id = group_id
        self.timeout = 2.0 

    def recuperer_cibles(self):
        """
        Récupère la liste des id de drapeaux à capturer
        Retourne une liste d'entiers
        """
        try:
            response = requests.get(f"{self.api_url}/list", timeout=self.timeout)
            response.raise_for_status() # Erreur si code != 200
            
            data = response.json()
            return data.get("markers", [])
            
        except requests.exceptions.RequestException as e:
            print(f"Impossible de récupérer la liste : {e}")
            return []

    def envoyer_position(self, x, y, angle=0):
        """
        Envoie la position du robot
        x, y en cm. angle en degrés.
        """
        params = {
            "id": self.group_id,
            "x": int(x),
            "y": int(y),
            "angle": int(angle)
        }
        try:
            response = requests.post(f"{self.api_url}/pos", params=params, timeout=0.5)
            
            if response.status_code == 200 or response.status_code == 503 : #pour test_pos
                print(f"OK Position envoyée : x={x}, y={y}, a={angle}")
                return True
            else:
                print(f"erreur : Le serveur a répondu alors que code = 200: {response.status_code}")
                return False

        except requests.exceptions.RequestException as e:
            print(f"Erreur envoi position : {e}")
            return False
        
    
    def sector_name_to_id(name):
        res = "abcdefgh".index(name.lower())
        assert res >= 0 and res < 8
        return res


    def sector_id_to_name(self, sector_id):
        return "abcdefgh"[sector_id]


    def valider_capture(self, marker_id, secteur, est_interieur):
        """
        Valide un drapeau capturé
        marker_id = ID du marqueur
        param secteur = secteur
        est_interieur: 1 si cercle intérieur, 0 sinon
        """
        nv_sector = self.sector_id_to_name(secteur)
        params = {
            "id": marker_id,
            "sector": nv_sector,
            "inner": 1 if est_interieur else 0
        }
        
        if marker_id <= 4:
            print(f"Tentative d'envoi d'un marqueur repère ({marker_id}) ignorée")
            return False
        if marker_id > 14:
            print(f"Tentative d'envoi d'un marqueur robot ({marker_id}) ignorée")
            return False
        
        try:
            response = requests.post(f"{self.api_url}/marker", params=params, timeout=self.timeout)
            
            if response.status_code == 200:
                print(f"Drapeau {marker_id} validé par serveur")
                return True
            elif response.status_code == 503: #test
                print(f"Serveur en pause (503) markeur = {marker_id}")
                return True
            else:
                print(f"Serveur a refusé le drapeau {marker_id}. Code: {response.status_code}")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"Erreur validation drapeau : {e}")
            return False
            
"""
if __name__ == "__main__":
    client = ClientReseau(group_id=3)

    print("Récuperer la liste :")
    cibles = client.recuperer_cibles()
    print(f"Réponse serveur (Cibles) : {cibles}")

    if cibles:
        cible_test = cibles[0] # On prend le premier de la liste
        print(f"Tenter de valider {cible_test}")
        
        succes = client.valider_capture(cible_test, secteur="A", est_interieur=0) # de base on met secteur = A et pas a l'interieur
        
        if succes:
            print("SUCCÈS : Le serveur a accepté la capture")
        else:
            print("ÉCHEC : Le serveur a refusé")
    else:
        print("Pas de cibles récupérées")"""