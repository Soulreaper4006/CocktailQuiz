from datetime import datetime

from flask import Flask, render_template
from flask_wtf import FlaskForm
import requests
from wtforms import StringField
from wtforms.validators import DataRequired
from flask_wtf.csrf import CSRFProtect, CSRFError
import sqlite3
app = Flask(__name__)
app.secret_key = 'Ma clé secrète'

@app.route('/')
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


if __name__ == '__main__':
    app.run()
