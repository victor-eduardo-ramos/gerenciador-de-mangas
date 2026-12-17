def adicionar_manga():
    while True:
        manga = input("Digite o nome do manga: ").strip()
        if not manga:
            print("O nome não pode ficar vazio, tente novamente.")
        else:
            break
    
    with open("manga.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{manga}\n")
    print("Manga adicionado com sucesso!\n")

def listar_mangas():
    try:
        with open("manga.txt", "r", encoding="utf-8") as arquivo:
            print()
            print("Lista dos mangas salvos:")
            for linha in arquivo:
                print(f"- {linha.strip()}")
            print()
    except FileNotFoundError:
        print("Nenhum mangá cadastrado ainda.\n\n")
    

def remover_manga():
    mangas = []
    try:
        with open("manga.txt", "r", encoding="utf-8") as arquivo:
            for i in arquivo:
                mangas.append(i.strip())    
    except FileNotFoundError:
        print("Não tem nada")
        return
    if not mangas:
        print("Nenhum mangá cadastrado ainda.\n")
        return

    print()
    print("Qual mangá você quer remover?")
    print()
    
    for estado in range(len(mangas)):
        print(f"{estado+1}. {mangas[estado]}")
        

    while True:
        try:
            try:
                print()
                resposta = int(input("Número: "))
            except ValueError:
               raise ValueError("Não é um número, tente novamente")

            if resposta < 1 or resposta > len(mangas):
                raise ValueError("Número invalido, tente novamente")
            break
        except ValueError as e:
            print(f"Erro:", e)

    
    
    removido = mangas.pop(resposta - 1)
    
    with open("manga.txt", "w", encoding="utf-8") as arquivo:
        for manga in mangas:
            arquivo.write(f"{manga}\n")
    
    print(f"{removido} removido com sucesso!")
    print()

while True:
    try:
        try:
            print("Escolha um número\n1. Adicionar mangá\n2. Listar mangás\n3. Remover mangá\n4. Sair")
            numero = int(input())
        except ValueError:
            raise ValueError("Não é um número, tente novamente")

        if numero < 1 or numero > 4:
            raise ValueError("O número não está nas opções, tente novamente")

    except ValueError as e:
        print("Erro:", e)
        continue

    if numero == 1:
        adicionar_manga()
    elif numero == 2:
        listar_mangas()
    elif numero == 3:
        remover_manga()
    elif numero == 4:
        break