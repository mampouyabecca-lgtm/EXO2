while True:
    try:
        n1 = float(input("Entrez le premier nombre:"))
        n2 = float(input("Entrez le deuxieme nombre:"))
        n3 = float(input("Entrez le troisieme nombre:"))
        n4 = float(input("Entrez le quatrieme nombre:"))
        nombres = [n1, n2, n3, n4]
        nombres.sort(reverse=True)

        print("Du plus grand au plus petit on a :", nombres)
    
        nombres = [n1, n2, n3, n4]
        nombres.sort(reverse=True)

        print("Du plus grand au plus petit on a :", nombres)
    except ValueError :
        print("ce que vous avez rentre est incorrect") 