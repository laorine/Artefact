from .client_reseau import ClientReseau

if __name__ == "__main__":
    client = ClientReseau(group_id=3)
    
    test_x = 100
    test_y = 100
    test_angle = 90
    
    print(f"Test envoi : x={test_x}, y={test_y}, angle={test_angle}")

    succes = client.envoyer_position(test_x, test_y, test_angle)

    if succes:
        print("Succes = 0")
    else:
        print("Echec = 1")