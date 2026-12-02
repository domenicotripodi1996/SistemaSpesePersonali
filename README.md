# Sistema di Gestione delle Spese Personali e del Budget

Progetto universitario di Informatica – Università Telematica San Raffaele.

## Descrizione del progetto

Il programma consente di gestire le spese personali e i budget mensili attraverso un'interfaccia testuale a menu.

Le principali funzionalità sono:

- Gestione delle categorie di spesa.
- Inserimento delle spese con data, importo, categoria e descrizione.
- Definizione dei budget mensili per categoria.
- Visualizzazione dei report delle spese.
- Consultazione dell'elenco completo delle spese.

## Tecnologie utilizzate

- Linguaggio: Python.
- Database: SQLite.
- Versione compatibile: Python 3.10 o successiva.
- Librerie standard:
  - `sqlite3` per la gestione del database.
  - `datetime` per la gestione e il controllo delle date.

Non sono necessarie librerie esterne.

## Requisiti per l'esecuzione

Per eseguire il programma è necessario:

- Python 3.10 o versione successiva.
- Un sistema operativo Windows, Linux o macOS.
- Le librerie standard incluse in Python.

## Struttura del progetto

```text
SistemaSpesePersonali/
│
├── main.py
├── database.py
├── database.sql
└── README.md
```

## Istruzioni per l'esecuzione

1. Installare Python 3.10 o versione successiva.
2. Scaricare o clonare il repository GitHub.
3. Aprire il terminale nella cartella del progetto.
4. Avviare il programma con il seguente comando:

```bash
python main.py
```

Su Windows è possibile utilizzare anche:

```bash
py main.py
```

Non è richiesta alcuna compilazione.

Il database SQLite viene creato automaticamente dal programma al primo avvio.

## Database SQL

Il file `database.sql` contiene:

- La creazione della tabella `categorie`.
- La creazione della tabella `spese`.
- La creazione della tabella `budget`.
- Le chiavi primarie e le chiavi esterne.
- I vincoli di integrità.
- Alcuni dati di esempio.

## Autore

Domenico Tripodi

Università Telematica San Raffaele
