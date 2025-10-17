from flask import Flask, render_template, request
from datetime import datetime

from flask import Flask, render_template
from flask_wtf import FlaskForm
import requests
from wtforms import StringField
from wtforms.validators import DataRequired
from flask_wtf.csrf import CSRFProtect, CSRFError
import sqlite3
app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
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
def hello_world():  # put application's code here
    return render_template('index.html')
def index():  # put application's code here
    return render_template('index.html')


class IngredientForm(FlaskForm):
    ingredient = StringField('ingredient', validators=[DataRequired()])
@app.route('/form', methods = ['GET','POST'])
def form():
    i_form = IngredientForm()
    if i_form.validate_on_submit():
        r = requests.get('https://www.thecocktaildb.com/api/json/v1/1/search.php?i=' + i_form.ingredient.data)
        reponse_json = r.json()
        return render_template('reponse.html',reponse_json=reponse_json)
    return render_template('form.html',form = i_form)

@app.route('/aclool')
def alcool():
    return "page alcool"

@app.route('/sansalcool')
def sans_alcool():
    return "page sans alcool"

if __name__ == "__main__":
    app.run(True)
