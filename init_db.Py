import sqlite3

connexion = sqlite3.connect("base_tontine.db")
cur = connexion.cursor()
cur.execute("PRAGMA foreign_keys = ON")

# On supprime d'abord les tables qui dépendent des autres
for table in ["versement", "adhesion", "tour", "membres", "tontine"]:
    cur.execute(f"DROP TABLE IF EXISTS {table}")

cur.execute("""CREATE TABLE tontine(
    num_tontine INTEGER PRIMARY KEY AUTOINCREMENT,
    date_debut DATE NOT NULL,
    duree_mois REAL NOT NULL,
    frequence TEXT NOT NULL,
    montant REAL)""")

cur.execute("""CREATE TABLE membres(
    num_membre INTEGER PRIMARY KEY AUTOINCREMENT,
    prenom TEXT NOT NULL,
    nom TEXT NOT NULL,
    numero_telephone TEXT,
    adresse TEXT)""")

cur.execute("""CREATE TABLE tour(
    num_tour INTEGER PRIMARY KEY AUTOINCREMENT,
    date_tour DATE NOT NULL)""")

cur.execute("""CREATE TABLE versement(
    num_tour INTEGER NOT NULL,
    num_membre INTEGER NOT NULL,
    montant REAL NOT NULL,
    PRIMARY KEY (num_tour, num_membre),
    FOREIGN KEY (num_tour) REFERENCES tour(num_tour),
    FOREIGN KEY (num_membre) REFERENCES membres(num_membre))""")

cur.execute("""CREATE TABLE adhesion(
    num_tontine INTEGER NOT NULL,
    num_membre INTEGER NOT NULL,
    PRIMARY KEY (num_tontine, num_membre),
    FOREIGN KEY (num_tontine) REFERENCES tontine(num_tontine),
    FOREIGN KEY (num_membre) REFERENCES membres(num_membre))""")

connexion.commit()
connexion.close()

    

    
