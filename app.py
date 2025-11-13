from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

from flask import Flask, render_template, request, session
from flask_wtf import FlaskForm
import requests
from wtforms import StringField
from wtforms.validators import DataRequired
from flask_wtf.csrf import CSRFProtect, CSRFError
import sqlite3

from enregistrement import tableau_score
from form import formulaire, choisirCocktail, tabIngredients
app = Flask(__name__)

@app.route('/alcool', methods=["GET", "POST"])
def quiz():



    result = None
    result_class = ""
    if request.method == "POST":
        reponse = request.form.get("q1", "").strip().lower()
        if reponse == "paris":
            result = "Bonne réponse 🎉"
            result_class = "correct"
        else:
            result = "Mauvaise réponse 😅"
            result_class = "wrong"
    return render_template("test.html", result=result, result_class=result_class)
app.secret_key = 'Ma clé secrète'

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
