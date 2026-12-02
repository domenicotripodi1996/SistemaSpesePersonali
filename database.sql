-- ============================================================
-- Sistema di Gestione delle Spese Personali e del Budget
-- Script SQL per SQLite
-- Universita Telematica San Raffaele
-- ============================================================

PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

-- 1. Tabella delle categorie
CREATE TABLE IF NOT EXISTS categorie (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL UNIQUE CHECK(length(trim(nome)) > 0)
);

-- 2. Tabella delle spese
CREATE TABLE IF NOT EXISTS spese (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data TEXT NOT NULL,
    importo REAL NOT NULL CHECK(importo > 0),
    categoria_id INTEGER NOT NULL,
    descrizione TEXT,
    FOREIGN KEY (categoria_id) REFERENCES categorie(id)
);

-- 3. Tabella dei budget mensili
CREATE TABLE IF NOT EXISTS budget (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mese TEXT NOT NULL,
    categoria_id INTEGER NOT NULL,
    importo REAL NOT NULL CHECK(importo > 0),
    UNIQUE(mese, categoria_id),
    FOREIGN KEY (categoria_id) REFERENCES categorie(id)
);

-- ============================================================
-- DATI DI ESEMPIO
-- ============================================================

-- Categorie di esempio
INSERT OR IGNORE INTO categorie (nome) VALUES
    ('Alimentari'),
    ('Trasporti'),
    ('Bollette'),
    ('Svago');

-- Spese di esempio
-- La categoria viene individuata tramite il nome per non
-- dipendere da un valore fisso dell'identificativo.
INSERT INTO spese (data, importo, categoria_id, descrizione)
SELECT '2026-12-02', 25.50, id, 'Spesa supermercato'
FROM categorie
WHERE nome = 'Alimentari'
  AND NOT EXISTS (
      SELECT 1
      FROM spese
      WHERE data = '2026-12-02'
        AND importo = 25.50
        AND descrizione = 'Spesa supermercato'
        AND categoria_id = categorie.id
  );

-- Budget di esempio per dicembre 2026
INSERT INTO budget (mese, categoria_id, importo)
SELECT '2026-12', id, 300.00
FROM categorie
WHERE nome = 'Alimentari'
  AND NOT EXISTS (
      SELECT 1
      FROM budget
      WHERE mese = '2026-12'
        AND categoria_id = categorie.id
  );

COMMIT;

-- Fine dello script SQL.
