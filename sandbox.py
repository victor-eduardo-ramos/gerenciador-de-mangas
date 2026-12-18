import sqlite3

conn = sqlite3.connect("teste.db")   
cur = conn.cursor()                  

status = ["lendo", "completo", "pausado"]

def criar_tabela():
    cur.execute("CREATE TABLE IF NOT EXISTS obra (id INTEGER PRIMARY KEY, titulo TEXT, volume_atual	INTEGER, volume_total INTEGER, status TEXT)")



def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()
        if texto == "":
            print("Está vazio, tente novamente")
            continue
        return texto
           

def ler_status():
    for numero, opcao in enumerate(status, 1):
        print(f"{numero} - {opcao}")
    escolha = ler_inteiro("Status: ", 1, len(status))
    return status[escolha - 1]


def ler_inteiro(mensagem, minimo=0, maximo=None):
    while True:
        try:
            numero = int(input(mensagem))
        except ValueError:
            print("Isso não é um número")
            continue

        if numero < minimo:
            print(f"Não pode ser menor que {minimo}")
            continue

        if maximo is not None and numero > maximo:
            print(f"Não pode ser maior que {maximo}")
            continue


        return numero
            
def cadastrar():
    titulo = ler_texto("Titulo: ")
    volume_total = ler_inteiro("Volume total: ")
    volume_atual = ler_inteiro("Volume atual: ", 0, volume_total)
    status_pergunta = ler_status()
    cur.execute("INSERT INTO obra (titulo, volume_atual, volume_total, status) VALUES (?, ?, ?, ?)", (titulo, volume_atual, volume_total, status_pergunta))
    conn.commit()      



def listar():
    cur.execute("SELECT id, titulo, volume_atual, volume_total, status FROM obra")
    linhas = cur.fetchall()

    if not linhas:
        print("Nenhum mangá cadastrado")
        return

    for id_obra, titulo, atual, total, situacao in linhas:
        print(f"{id_obra} - {titulo} ({atual}/{total}) {situacao}")            


def atualizar():
    listar()
    id_obra = ler_inteiro("ID do mangá: ", 1)

    cur.execute("SELECT volume_total FROM obra WHERE id = ?", (id_obra,))
    linha = cur.fetchone()

    if linha is None:
        print("Mangá não encontrado")
        return

    volume_total = linha[0]
    novo_volume = ler_inteiro("Novo volume atual: ", 0, volume_total)

    cur.execute("UPDATE obra SET volume_atual = ? WHERE id = ?", (novo_volume, id_obra))
    conn.commit()
    print("Volume atualizado")


def apagar():
    listar()
    id_obra = ler_inteiro("ID do mangá: ", 1)

    cur.execute("SELECT titulo FROM obra WHERE id = ?", (id_obra,))
    linha = cur.fetchone()

    if linha is None:
        print("Mangá não encontrado")
        return

    titulo = linha[0]
    resposta = input(f"Apagar {titulo}? (s/n) ").strip().lower()

    if resposta != "s":
        print("Cancelado")
        return

    cur.execute("DELETE FROM obra WHERE id = ?", (id_obra,))
    conn.commit()
    print(f"{titulo} apagado")







def menu():
    while True:
        print()
        print("1 - Cadastrar mangá")
        print("2 - Ver todos")
        print("3 - Atualizar volume")
        print("4 - Apagar mangá")
        print("5 - Sair")
        opcao = ler_inteiro("Opção: ", 1, 5)

        if opcao == 1:
            print()
            cadastrar()
            print()
        elif opcao == 2:
            print()
            listar()
            print()
        elif opcao == 3:
            print()
            atualizar()
            print()
        elif opcao == 4:
            apagar()
        else:
            print("Até mais!")
            break




criar_tabela()
menu()
conn.close()