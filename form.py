import requests
from flask import render_template, session, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import DataRequired
from flask import request


class IngredientForm(FlaskForm):
    ingredient = StringField('ingredient', validators=[DataRequired()])

def choisirCocktail() :
    cocktail = requests.get("https://www.thecocktaildb.com/api/json/v1/1/random.php")
    cocktailjson = cocktail.json()  # Attention le cocktail change quand on refresh la page (c'est peut être pour ça la bdd ?)
    print(cocktailjson)
    return cocktailjson

def tabIngredients(cocktailjson) :
    strIngredients = []
    for i in range(1, 16):
        strIngredient = "strIngredient" + str(i)
        ingredient = cocktailjson["drinks"][0][strIngredient]
        if ingredient != None:
            ingredient = ingredient.lower()
            strIngredients.append(ingredient)
    return strIngredients

def formulaire(cocktailjson,strIngredients,nbIngredients,guesses) :
    accepted =""
    i_form = IngredientForm()
    nomCocktail = cocktailjson["drinks"][0]["strDrink"]
    imgCocktail = cocktailjson["drinks"][0]["strDrinkThumb"]
    alcoholic = cocktailjson["drinks"][0]["strAlcoholic"]
    alcoholic = alcoholic == "Alcoholic"
    if i_form.validate_on_submit():
        reponseUtilisateur = i_form.ingredient.data
        if reponseUtilisateur != None :
            reponseUtilisateur = reponseUtilisateur.lower()
        r = requests.get('https://www.thecocktaildb.com/api/json/v1/1/search.php?i=' + reponseUtilisateur)
        reponse_json = r.json()
        correct = False
        if reponseUtilisateur in strIngredients and reponseUtilisateur not in guesses:
            guesses.append(reponseUtilisateur)
            strIngredients.remove(reponseUtilisateur)
            nbIngredients = nbIngredients - 1
            session['nbIngredients'] = nbIngredients

            if nbIngredients == 0:
                score_final = len(guesses) * 10 * 2
                cocktail_trouve = nomCocktail

                return redirect(url_for('saisie_score', score=score_final, objet=cocktail_trouve))

            correct = True
            accepted = request.cookies.get('accepted')

        return render_template('quizz.html', form=i_form, reponse_json=reponse_json, correct=correct,nbIngredients=nbIngredients,imgCocktail=imgCocktail,nomCocktail=nomCocktail,accepted=accepted,alcoholic=alcoholic)
    return render_template('quizz.html', form=i_form,imgCocktail=imgCocktail,nbIngredients=nbIngredients,nomCocktail=nomCocktail,accepted=accepted,alcoholic=alcoholic)