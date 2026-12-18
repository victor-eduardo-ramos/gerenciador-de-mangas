# Gerenciador de Leitura de Mangás

Programa de terminal em Python para acompanhar a leitura de mangás, com os dados salvos em um banco SQLite.


## Funcionalidades

- Cadastrar mangá (título, volumes e status)
- Ver todos os mangás cadastrados
- Atualizar o volume atual
- Apagar mangá, com confirmação

As entradas são validadas: letras no lugar de número são recusadas, e o volume atual não pode passar do total.

## Como rodar

```
python main.py
```

Precisa só do Python 3. O banco `mangas.db` é criado sozinho na primeira execução.

## Decisões técnicas

- **`?` no SQL em vez de f-string:** protege contra SQL injection e não quebra com títulos que têm aspas.
- **Validação antes de gravar:** o banco nunca recebe dado incompleto ou impossível.
- **Status fixo (lendo, completo, pausado):** evita que "lendo" e "Lendo" virem valores diferentes.
- **Banco fora do GitHub:** o `.db` guarda dados, não código.

## Evolução

TXT → JSON → SQLite (atual). As versões antigas estão no histórico de commits.

## Próximos passos

- PostgreSQL
- Buscar dados dos mangás em uma API pública
- API com login
- Colocar no ar