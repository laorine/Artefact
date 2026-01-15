import sys
from client_reseau import ClientReseau

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Nb arguments invalides")
        sys.exit(1) 

    try:
        x = float(sys.argv[1])
        y = float(sys.argv[2])
        alpha = float(sys.argv[3])
    except ValueError:
        print("Erreur: X, Y et Alpha doivent être des nombres.")
        sys.exit(1)

    try:
        client = ClientReseau(group_id=3)
        
        print(f"Test envoi : x={x}, y={y}, angle={alpha}")
        
        succes = client.envoyer_position(x, y, alpha)

        if succes:
            print("Succes")
            sys.exit(0)
        else:
            print("Echec")
            sys.exit(1)

    except Exception as e:
        print(f"Erreur inattendue : {e}")
        sys.exit(1)