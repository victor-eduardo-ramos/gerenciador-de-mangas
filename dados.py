<<<<<<< HEAD
import json

def carregar_mangas():
    try:
        with open("mangas.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []


def salvar_mangas(mangas):
    with open("mangas.json", "w", encoding="utf-8") as arquivo:
=======
import json

def carregar_mangas():
    try:
        with open("mangas.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []


def salvar_mangas(mangas):
    with open("mangas.json", "w", encoding="utf-8") as arquivo:
>>>>>>> ce96bfef0c499f1b82a8db91c452b985d6f5c9c6
        json.dump(mangas, arquivo, ensure_ascii=False, indent=2)