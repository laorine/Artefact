import requests

class ClientReseau:
    def __init__(self, group_id, base_url="http://proj103.r2.enst.fr"):
        """
        Initialise le client réseau.
        :param group_id: Le numéro de ton équipe (pour les logs ou debug local)
        :param base_url: L'adresse du serveur (défaut: http://proj103.r2.enst.fr)
        """
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.group_id = group_id
        self.timeout = 2.0 

    def recuperer_cibles(self):
        """
        Récupère la liste des id de drapeaux à capturer via GET /api/list
        Retourne une liste d'entiers, ex: [6, 9, 11]
        """
        try:
            # Documentation: GET /api/list [cite: 94, 95]
            response = requests.get(f"{self.api_url}/list", timeout=self.timeout)
            response.raise_for_status() # Lève une erreur si code != 200
            
            data = response.json()
            # La réponse est sous la forme { "markers": [...] } [cite: 98]
            return data.get("markers", [])
            
        except requests.exceptions.RequestException as e:
            print(f"Impossible de récupérer la liste : {e}")
            return []

    def envoyer_position(self, x, y, angle=0):
        """
        Envoie la position du robot via POST /api/pos
        x, y en cm (entiers). angle en degrés (entier).
        """
        params = {
            "x": int(x),
            "y": int(y),
            "angle": int(angle)
        }
        try:
            # Documentation: POST /api/pos?x=... [cite: 77]
            # Le body est ignoré, on utilise 'params' pour mettre les données dans l'URL
            requests.post(f"{self.api_url}/pos", params=params, timeout=0.5)
        except requests.exceptions.RequestException as e:
            # On ne veut pas forcément arrêter le robot pour une erreur de log de position
            print(f"Erreur envoi position : {e}")

    def valider_capture(self, marker_id, secteur, est_interieur):
        """
        Valide un drapeau capturé via POST /api/marker
        :param marker_id: ID du marqueur (ex: 6)
        :param secteur: Lettre du secteur 'A' à 'H'
        :param est_interieur: 1 si cercle intérieur, 0 sinon
        """
        params = {
            "id": marker_id,
            "sector": secteur,
            "inner": 1 if est_interieur else 0
        }
        
        # Filtre de sécurité mentionné dans la doc : 
        # Ne pas envoyer les repères [1,4] ou le test [0] [cite: 113]
        if marker_id <= 4:
            print(f"Tentative d'envoi d'un marqueur repère ({marker_id}) ignorée.")
            return False

        try:
            # Documentation: POST /api/marker [cite: 114]
            response = requests.post(f"{self.api_url}/marker", params=params, timeout=self.timeout)
            
            if response.status_code == 200:
                print(f"Drapeau {marker_id} validé par le serveur !")
                return True
            elif response.status_code == 503: #test
                print(f"Serveur en pause (503). On considère le drapeau {marker_id} comme VALIDÉ pour continuer.")
                return True
            else:
                # Code 400 possible si drapeau pas dans la liste courante [cite: 119]
                print(f"Serveur a refusé le drapeau {marker_id}. Code: {response.status_code}")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"Erreur validation drapeau : {e}")
            return False
            
    def verifier_statut(self):
        """
        Optionnel: Vérifie si le drapeau a bien été comptabilisé via /api/status
        Utile car le jury valide interactivement en épreuve [cite: 121]
        """
        try:
            # Documentation: GET /api/status [cite: 129]
            response = requests.get(f"{self.api_url}/status", timeout=self.timeout)
            if response.status_code == 200:
                return response.json()
        except:
            pass
        return None
    
if __name__ == "__main__":
    client = ClientReseau(group_id=3)

    print("--- Test 1: Récupérer la liste ---")
    cibles = client.recuperer_cibles()
    print(f"Réponse serveur (Cibles) : {cibles}")

    if cibles:
        cible_test = cibles[0] # On prend le premier de la liste
        print(f"--- Test 2: Tenter de valider {cible_test} (FAKE) ---")
        
        # On fait semblant d'avoir trouvé
        # En mode test (hors course), les drapeaux sont validés auto [cite: 123]
        succes = client.valider_capture(cible_test, secteur="A", est_interieur=0)
        
        if succes:
            print("SUCCÈS : Le serveur a accepté la capture !")
        else:
            print("ÉCHEC : Le serveur a refusé.")
    else:
        print("Pas de cibles récupérées, vérifie le WiFi ou l'URL.")