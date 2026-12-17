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
            print("Não pode ser negativo")
            continue

        if maximo is not None and numero > maximo:
            print(f"Não pode ser maior que {maximo}")
            continue


        return numero
            
def cadastrar():
    titulo = ler_texto("Titulo: ")
    volume_total = ler_inteiro("Volume total: ")
    volume_atual = ler_inteiro("Volume atual: ")
    status_pergunta = ler_status()
    cur.execute(f"INSERT INTO obra (titulo, volume_atual, volume_total, status) VALUES (?, ?, ?, ?)", (titulo, volume_atual, volume_total, status_pergunta))
    conn.commit()      


criar_tabela()
cadastrar()

cur.execute("SELECT * FROM obra")
print(cur.fetchall())                
conn.close()