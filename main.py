def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a +b

if __name__ == '__main__':       
    nb_termes = input("Combien de termes voulez-vous : ")

    if nb_termes.isdigit() :
        nb_termes = int(nb_termes)
        print(f"Les {nb_termes} premiers termes de fibonacci sont : ")
        fibonacci(nb_termes)
        print("")
    else :
        print("Veuillez entrer un nombre")


      