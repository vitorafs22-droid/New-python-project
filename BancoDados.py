import sqlite3

BANCO = "banco.db"


def conectar():
    return sqlite3.connect(BANCO)


def criar_banco():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ponto(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    funcionario TEXT NOT NULL,
    data TEXT NOT NULL,
    horas REAL NOT NULL
    )
   """)

    cursor.execute("SELECT COUNT(*) FROM ponto")

    if cursor.fetchone()[0] == 0:

        registros = [
    ("João Silva", "12/05/2026", 8),
    ("João Silva", "13/05/2026", 10.5),
    ("João Silva", "14/05/2026", 5.5),
    ("João Silva", "15/05/2026", 9)
    ]

        cursor.executemany(
            "INSERT INTO ponto(funcionario,data,horas) VALUES(?,?,?)",
            registros
        )

    conn.commit()
    conn.close()


def adicionar_ponto(funcionario, data, horas):

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO ponto(funcionario,data,horas)
        VALUES(?,?,?)
    """,(funcionario,data,horas))

    conn.commit()
    conn.close()

def pegar_todos_pontos():

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id,funcionario,data,horas
    FROM ponto
    ORDER BY id
    """)

    dados = cursor.fetchall()

    conn.close()

    return dados


def excluir_ponto(id_ponto):

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM ponto WHERE id=?",
        (id_ponto,)
    )

    conn.commit()
    conn.close()


def calcular_total():

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(horas) FROM ponto")

    total = cursor.fetchone()[0]

    conn.close()

    if total is None:
        return 0

    return total