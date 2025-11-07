import sqlite3
from sqlite3 import OperationalError

from flask import Flask, render_template

app = Flask(__name__)

BD_CHEMIN = 'joueur.db'



def init_db():
    cur = sqlite3.connect(BD_CHEMIN, check_same_thread=False)
    cur.row_factory = sqlite3.Row  # Permet d'accéder aux colonnes par leur nom
    try:
        # Création de la table Joueur avec les colonnes nom, score, objet
        cur.execute('''
            CREATE TABLE IF NOT EXISTS Joueur (
                nom TEXT NOT NULL,
               score INTEGER NOT NULL,                
               objet TEXT
           )
        ''')
        cur.commit()
        print("Table joueur créée.")
    except OperationalError:
        print("Joueur existe deja")
    finally:
        cur.close()

#Code pour obtenir un tableau de score sur le site
def ajouter_joueur(nom, score, objet):
    cur = sqlite3.connect(BD_CHEMIN, check_same_thread=False)
    cur.row_factory = sqlite3.Row  # Permet d'accéder aux colonnes par leur nom

    # Insertion d'un nouveau joueur dans la table Joueur
    cur.execute('INSERT INTO Joueur (nom, score, objet) VALUES (?, ?, ?)', (nom, score, objet))
    cur.commit()
    cur.close()


def update_joueur(nom, score, objet):
    cur = sqlite3.connect(BD_CHEMIN, check_same_thread=False)
    cur.row_factory = sqlite3.Row  # Permet d'accéder aux colonnes par leur nom

    # Mise à jour du score et de l'objet d'un joueur existant
    cur.execute('UPDATE Joueur SET score = ?, objet = ? WHERE nom = ?', (score, objet, nom))
    cur.commit()
    cur.close()

#Permet d'aller voir la base de donnée sur le site
@app.route('/tableau_score', methods=['GET','POST'])
def tableau_score():
    conn = sqlite3.connect(BD_CHEMIN, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        cur = conn.execute('SELECT * FROM Joueur ORDER BY score DESC') # Récupère tous les joueurs triés par score décroissant
        rows = cur.fetchall() # Récupère toutes les lignes du résultat
        joueur = [dict(row) for row in rows] # Convertit chaque ligne en dictionnaire pour faciliter l'accès dans le template
    finally:
        conn.close()
    return render_template('tableau.html', joueur=joueur)


if __name__ == '__main__':
    init_db()
    app.run()

