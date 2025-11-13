from flask import Flask, render_template, request, redirect, url_for, session, make_response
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

from enregistrement import tableau_score, ajouter_joueur, init_db
from form import formulaire, choisirCocktail, tabIngredients

app = Flask(__name__)

app.secret_key = 'Ma clé secrète'
init_db() # Initialisation de la base de données, elle sera créée à chaque fois que l'application démarre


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

@app.route('/form/newwithoutalcohol', methods=['POST'])
def new_cocktail_without_alcohol():
    session.pop('cocktail', None)
    session.pop('nbIngredients', None)
    session.pop('guesses', None)
    return redirect(url_for('sans_alcool'))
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
    resp = make_response(redirect(url_for('form')))
    resp.set_cookie('accepted', '', expires=0)
    return formulaire(cocktailjson,strIngredients, nbIngredients,guesses)


@app.route('/sansalcool')
def sans_alcool():
    cocktailjson = session.get('cocktail')
    if cocktailjson is None:
       cocktailjson = choisirCocktail()
       session['cocktail'] = cocktailjson
    alcool = cocktailjson["drinks"][0]["strAlcoholic"]
    while (alcool != "Non alcoholic"):
        cocktailjson = choisirCocktail()
        session['cocktail'] = cocktailjson
        alcool = cocktailjson["drinks"][0]["strAlcoholic"]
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
    return formulaire(cocktailjson, strIngredients, nbIngredients, guesses)

#Permet d'aller voir la base de donnée sur le site
@app.route('/tableau_score', methods=['GET','POST'])
def tableau():
    return tableau_score()
@app.route('/accept')
def accept():
    # Crée une réponse qui redirige vers la page principale
    resp = make_response(redirect(url_for('form')))
    # Ajoute un cookie 'accepted' valable 30 jours
    resp.set_cookie('accepted', 'true', max_age=30*24*60*60)
    return resp
@app.route('/reset')
def reset():
    session['accepted'] = True
    session.pop('cocktail', None)
    session.pop('nbIngredients', None)
    session.pop('guesses', None)

    return redirect(url_for('form'))

if __name__ == "__main__":
    app.run(debug=True)
