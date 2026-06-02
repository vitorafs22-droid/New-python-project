import os
import sqlite3

BANCO = "ponto.db"


def criar_banco():
    conn = sqlite3.connect(BANCO)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Ponto (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        data DATETIME NOT NULL,
        horas REAL NOT NULL
    )
    """)

    conn.commit()

    # Dados para teste
    cursor.execute("SELECT COUNT(*) FROM Ponto")
    total = cursor.fetchone()[0]

    if total == 0:
        cursor.execute(
            "INSERT INTO Ponto (data, horas) VALUES (?, ?)",
            ("2026-05-12", 8)
        )

        cursor.execute(
            "INSERT INTO Ponto (data, horas) VALUES (?, ?)",
            ("2026-05-13", 10.5)
        )

        cursor.execute(
            "INSERT INTO Ponto (data, horas) VALUES (?, ?)",
            ("2026-05-14", 5.5)
        )

        cursor.execute(
            "INSERT INTO Ponto (data, horas) VALUES (?, ?)",
            ("2026-05-15", 8)
        )

        conn.commit()

    conn.close()


def pegar_todos_pontos():
    conn = sqlite3.connect(BANCO)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Ponto")

    dados = cursor.fetchall()

    conn.close()

    return dados


def excluir_ponto(id_ponto):
    conn = sqlite3.connect(BANCO)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM Ponto WHERE id = ?",
        (id_ponto,)
    )

    conn.commit()
    conn.close()