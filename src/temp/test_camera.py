import sys
import math
from triangulation2 import *

def run_test():
    if len(sys.argv) != 6:
        print("Usage: python3 test_pos.py <ID_A> <ID_B> <X_Attendu> <Y_Attendu> <Precision_N>")
        sys.exit(1)

    try:
        id_a = int(sys.argv[1])
        id_b = int(sys.argv[2])
        target_x = float(sys.argv[3])
        target_y = float(sys.argv[4])
        precision = float(sys.argv[5])
    except ValueError:
        print("Erreur : Les arguments doivent etre int")
        sys.exit(1)

    if id_a not in BALISES or id_b not in BALISES:
        print("Erreur : IDs de balises invalides.")
        sys.exit(1)


if __name__ == "__main__":
    run_test()