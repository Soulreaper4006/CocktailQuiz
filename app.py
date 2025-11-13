from flask import Flask, render_template, request, redirect, url_for, session
#redierct permet de rediriger vers une autre page
#url_for permet de générer des URL pour les fonctions de vue

from datetime import datetime

from flask import Flask, render_template
from flask_wtf import FlaskForm
import requests
from wtforms import StringField
from wtforms.validators import DataRequired
from flask_wtf.csrf import CSRFProtect, CSRFError
import sqlite3

from enregistrement import tableau_score, ajouter_joueur
from form import formulaire, choisirCocktail, tabIngredients

app = Flask(__name__)

@app.route('/alcool', methods=["GET", "POST"])
def quiz():

    result = None
    result_class = ""
    if request.method == "POST":
        reponse = request.form.get("q1", "").strip().lower()
        if reponse == "paris":

            #Pour faire un test
            score_final = 10  # Simuler le score final
            cocktail_trouve = "Mojito"  # Simuler le cocktail trouvé

            # Redirection vers la nouvelle route avec les paramètres
            # En passant le score et l'objet dans les paramètres de l'URL.
            return redirect(url_for('saisie_score', score=score_final, objet=cocktail_trouve))

        else:
            result = "Mauvaise réponse 😅"
            result_class = "wrong"
    return render_template("test.html", result=result, result_class=result_class)
app.secret_key = 'Ma clé secrète'


@app.route('/saisie_score', methods=['GET'])
def saisie_score():
    score = request.args.get('score', 0) # Valeur par défaut 0 si non fourni
    objet = request.args.get('objet', 'Inconnu') # Valeur par défaut 'Inconnu' si non fourni

    return render_template('nom.html', score=score, objet=objet)


@app.route('/enregistrer_score', methods=['POST'])
def enregistrer_score():
    nom = request.form.get('nom')
    score_str = request.form.get('score')
    objet = request.form.get('objet')

    score = int(score_str)
    ajouter_joueur(nom, score, objet)


    return redirect(url_for('tableau'))

@app.route('/')
def hello_world():  # put application's code heree
    return render_template('index.html')




@app.route('/form/new', methods=['POST'])
def new_cocktail():
    session.pop('cocktail', None)
    session.pop('nbIngredients', None)
    session.pop('guesses', None)
    return redirect(url_for('form'))
@app.route('/form', methods = ['GET','POST'])
def form():
    cocktailjson = session.get('cocktail')
    if cocktailjson is None:
        cocktailjson = choisirCocktail()
        session['cocktail'] = cocktailjson

    strIngredients = tabIngredients(cocktailjson)
    print(strIngredients)

    nbIngredients = session.get('nbIngredients')
    if nbIngredients is None:
        nbIngredients = len(strIngredients)
        session['nbIngredients'] = nbIngredients

    guesses = session.get('guesses')
    if guesses is None:
        guesses = []
        session['guesses'] = guesses

    return formulaire(cocktailjson,strIngredients, nbIngredients,guesses)


@app.route('/sansalcool')
def sans_alcool():
    return "page sans alcool"

#Permet d'aller voir la base de donnée sur le site
@app.route('/tableau_score', methods=['GET','POST'])
def tableau():
    return tableau_score()

if __name__ == "__main__":
    app.run(True)
