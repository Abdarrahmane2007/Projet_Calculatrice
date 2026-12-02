print("=== Calculatrice ===")
print("1. Addition")
print("2. Soustraction")
print("3. Multiplication")
print("4. Division")

choix = input("Choisissez une operation (1, 2, 3 ou 4) : ")

if choix in ("1", "2", "3", "4"):
    a = float(input("Entrez le premier nombre : "))
    b = float(input("Entrez le deuxieme nombre : "))

    if choix == "1":
        print("Resultat :", a + b)
    elif choix == "2":
        print("Resultat :", a - b)
    elif choix == "3":
        print("Resultat :", a * b)
    elif b == 0:
        print("Erreur : division par zero impossible.")
    else:
        print("Resultat :", a / b)
else:
    print("Choix invalide.")