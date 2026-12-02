
import sqlite3
from datetime import datetime

def crea_database():

    # Connessione al database
    connessione = sqlite3.connect("spese_personali.db")

    # Attivazione delle chiavi esterne
    connessione.execute("PRAGMA foreign_keys = ON")

    cursore = connessione.cursor()

    # TABELLA CATEGORIE
    cursore.execute("""
    CREATE TABLE IF NOT EXISTS categorie (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL UNIQUE CHECK(length(trim(nome)) > 0
    ))
    """)
    
    # TABELLA SPESE
    cursore.execute("""
    CREATE TABLE IF NOT EXISTS spese (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        data TEXT NOT NULL,
        importo REAL NOT NULL CHECK(importo > 0),
        categoria_id INTEGER NOT NULL,
        descrizione TEXT,
        FOREIGN KEY (categoria_id) REFERENCES categorie(id)
    )
    """)

    # TABELLA BUDGET
    cursore.execute("""
    CREATE TABLE IF NOT EXISTS budget (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        mese TEXT NOT NULL,
        categoria_id INTEGER NOT NULL,
        importo REAL NOT NULL CHECK(importo > 0),
        UNIQUE(mese, categoria_id),
        FOREIGN KEY (categoria_id) REFERENCES categorie(id)
    )
    """)

    connessione.commit()
    connessione.close()

    print("Database creato correttamente!")
    print("Tabelle create: categorie, spese, budget")



# Avvio della creazione del database
crea_database()

def gestione_categorie():

    connessione = sqlite3.connect("spese_personali.db")
    cursore = connessione.cursor()

    print("\n--- GESTIONE CATEGORIE ---")

    nome = input("Inserisci il nome della categoria: ")

    # Controllo del campo vuoto
    if nome.strip() == "":
        print("Errore: il nome non può essere vuoto.")
        connessione.close()
        return

    # Controllo se la categoria esiste già
    cursore.execute(
        "SELECT id FROM categorie WHERE nome = ?",
        (nome.strip(),)
    )

    risultato = cursore.fetchone()

    if risultato is not None:
        print("La categoria esiste già.")
    else:

        # Inserimento nel database
        cursore.execute(
            "INSERT INTO categorie (nome) VALUES (?)",
            (nome.strip(),)
        )

        connessione.commit()

        print("Categoria inserita correttamente!")

    connessione.close()

def inserisci_spesa():

    connessione = sqlite3.connect("spese_personali.db")
    cursore = connessione.cursor()

    print("\n--- INSERIMENTO SPESA ---")

    # Inserimento data
    data = input("Inserisci la data (YYYY-MM-DD): ")

    try:
        datetime.strptime(data, "%Y-%m-%d")
    except ValueError:
        print("Errore: formato data non valido.")
        connessione.close()
        return

    # Inserimento importo
    try:
        importo = float(input("Inserisci l'importo: ").replace(",", "."))
    except ValueError:
        print("Errore: importo non valido.")
        connessione.close()
        return

    if importo <= 0:
        print("Errore: l'importo deve essere maggiore di zero.")
        connessione.close()
        return

    # Inserimento categoria
    categoria = input("Inserisci la categoria: ").strip()

    cursore.execute(
        "SELECT id FROM categorie WHERE nome = ?",
        (categoria,)
    )

    risultato = cursore.fetchone()

    if risultato is None:
        print("Errore: la categoria non esiste.")
        connessione.close()
        return

    categoria_id = risultato[0]

    # Descrizione
    descrizione = input("Inserisci una descrizione (facoltativa): ")

    # Salvataggio
    cursore.execute("""
        INSERT INTO spese
        (data, importo, categoria_id, descrizione)
        VALUES (?, ?, ?, ?)
    """, (data, importo, categoria_id, descrizione))

    connessione.commit()
    connessione.close()

    print("Spesa inserita correttamente!")

def definisci_budget():

    connessione = sqlite3.connect("spese_personali.db")
    cursore =connessione.cursor()

    print("\n--- DEFINIZIONE BUDGET MENSILE ---")

    # Inserimento del mese
    mese = input("Inserisci il mese (YYYY-MM): ")

    try:
        datetime.strptime(mese, "%Y-%m")
    except ValueError:
        print("Errore: formato mese non valido.")
        connessione.close()
        return

    # Inserimento categoria
    categoria = input("Inserisci la categoria: ").strip()

    cursore.execute(
        "SELECT id FROM categorie WHERE nome = ?",
        (categoria,)
    )

    risultato = cursore.fetchone()

    if risultato is None:
        print("Errore: la categoria non esiste.")
        connessione.close()
        return

    categoria_id = risultato[0]

    # Inserimento importo budget
    try:
        importo = float(input("Inserisci l'importo del budget: ").replace(",", "."))
    except ValueError:
        print("Errore: importo non valido.")
        connessione.close()
        return

    if importo <= 0:
        print("Errore: il budget deve essere maggiore di zero.")
        connessione.close()
        return

    # Salvataggio o aggiornamento budget
    cursore.execute("""
        INSERT INTO budget (mese, categoria_id, importo)
        VALUES (?, ?, ?)
        ON CONFLICT(mese, categoria_id)
        DO UPDATE SET importo = excluded.importo
    """, (mese, categoria_id, importo))

    connessione.commit()
    connessione.close()

    print("Budget mensile salvato correttamente!")

def visualizza_report():

    connessione = sqlite3.connect("spese_personali.db")
    cursore = connessione.cursor()

    while True:

        print("\n===== VISUALIZZAZIONE REPORT =====")
        print("1. Totale spese per categoria")
        print("2. Spese mensili vs budget")
        print("3. Elenco completo delle spese")
        print("4. Ritorna al menu principale")

        scelta = input("Inserisci la tua scelta: ")

        match scelta:

            case "1":
                print("\n--- TOTALE SPESE PER CATEGORIA ---")

                cursore.execute("""
                SELECT MIN(TRIM(categorie.nome)),
                       COALESCE(SUM(spese.importo), 0)
                FROM categorie
                LEFT JOIN spese
                ON categorie.id = spese.categoria_id
                GROUP BY LOWER(TRIM(categorie.nome))
                ORDER BY LOWER(TRIM(categorie.nome))
                """)

                risultati = cursore.fetchall()

                if risultati:
                    print("\nCategoria             Totale Speso")
                    print("-----------------------------------")

                    for categoria, totale in risultati:
                        print(f"{categoria:<22} {totale:.2f} euro")
                else:
                    print("Nessuna categoria presente.")

            case "2":
                print("\n--- SPESE MENSILI VS BUDGET ---")

                cursore.execute("""
                    SELECT budget.mese,
                           categorie.nome,
                           budget.importo,
                           COALESCE(SUM(spese.importo), 0)
                    FROM budget
                    JOIN categorie
                    ON budget.categoria_id = categorie.id
                    LEFT JOIN spese
                    ON spese.categoria_id = categorie.id
                    AND strftime('%Y-%m', spese.data) = budget.mese
                    GROUP BY budget.mese,
                             categorie.id,
                             categorie.nome,
                             budget.importo
                    ORDER BY budget.mese, categorie.nome
                """)

                risultati = cursore.fetchall()

                if risultati:
                    for mese, categoria, budget, speso in risultati:

                        print("\nMese:", mese)
                        print("Categoria:", categoria)
                        print(f"Budget: {budget:.2f} euro")
                        print(f"Speso: {speso:.2f} euro")

                        if speso > budget:
                            print("Stato: SUPERAMENTO BUDGET")
                        else:
                            print("Stato: BUDGET RISPETTATO")
                else:
                    print("Nessun budget presente.")

            case "3":
                print("\n--- ELENCO COMPLETO DELLE SPESE ---")

                cursore.execute("""
                    SELECT spese.data,
                           categorie.nome,
                           spese.importo,
                           spese.descrizione
                    FROM spese
                    JOIN categorie
                    ON spese.categoria_id = categorie.id
                    ORDER BY spese.data
                """)

                risultati = cursore.fetchall()

                if risultati:
                    print("\nData         Categoria       Importo     Descrizione")
                    print("------------------------------------------------------")

                    for data, categoria, importo, descrizione in risultati:
                        print(
                            f"{data:<13}"
                            f"{categoria:<16}"
                            f"{importo:<12.2f}"
                            f"{descrizione or ''}"
                        )
                else:
                    print("Nessuna spesa registrata.")

            case "4":
                print("Ritorno al menu principale.")
                break

            case _:
                print("Scelta non valida. Riprovare.")

    connessione.close()
