import sqlite3

conn = sqlite3.connect("teste.db")   # abre o arquivo (ou cria, se não existir)
cur = conn.cursor()                  # o "mensageiro" que executa SQL



def criar_tabela():
    cur.execute("CREATE TABLE IF NOT EXISTS obra (id INTEGER PRIMARY KEY, titulo TEXT, volume_atual	INTEGER, volume_total INTEGER, status TEXT)")

def cadastrar():
    titulo = input("Titulo: ")
    volume_atual = int(input("Volume atual: "))
    volume_total = int(input("Volume total: "))
    status = input("Status: ")
    cur.execute(f"INSERT INTO obra (titulo, volume_atual, volume_total, status) VALUES (?, ?, ?, ?)", (titulo, volume_atual, volume_total, status))


# cur.execute("UPDATE obra SET volume_atual = 200 WHERE id = 1")
conn.commit()                        # sem isso, o INSERT some quando o programa fecha

cur.execute("SELECT * FROM obra")
print(cur.fetchall())                # [(1, 'Ana')]  -> lista de tuplas
conn.close()