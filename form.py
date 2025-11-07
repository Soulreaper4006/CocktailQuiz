import requests
from flask import render_template
from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import DataRequired


class IngredientForm(FlaskForm):
    ingredient = StringField('ingredient', validators=[DataRequired()])
def formulaire() :
    # TODO stocker le cocktail quelque part pour faire en sorte qu'il ne change pas à chaque fois
    i_form = IngredientForm()
    cocktail = requests.get("https://www.thecocktaildb.com/api/json/v1/1/random.php")
    cocktailjson = cocktail.json()  # Attention le cocktail change quand on refresh la page (c'est peut être pour ça la bdd ?)
    print(cocktailjson)
    strIngredients = []
    for i in range(1, 16):
        strIngredient = "strIngredient" + str(i)
        ingredient = cocktailjson["drinks"][0][strIngredient]
        if ingredient != None:
            strIngredients.append(ingredient)
        else:
            break
    nbIngredients = len(strIngredients)
    if i_form.validate_on_submit():
        reponseUtilisateur = i_form.ingredient.data
        r = requests.get('https://www.thecocktaildb.com/api/json/v1/1/search.php?i=' + reponseUtilisateur)
        reponse_json = r.json()
        # TODO correct ou pas correct
        correct = False
        if reponseUtilisateur in strIngredients:
            # TODO enelever l'ingrédient de la liste, afficher un message en mode "bien joué t'as trouvé un ingrédient",
            strIngredients.remove(reponseUtilisateur)
            nbIngredients -= 1
            correct = True
        return render_template('form.html', form=i_form, reponse_json=reponse_json, correct=correct,
                               nbIngredients=nbIngredients)  # TODO afficher un message "bien joué" ou "perdu"
    return render_template('form.html', form=i_form)