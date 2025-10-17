from flask import Flask

app = Flask(__name__)


@app.route('/')
def accueil():  # put application's code here
    return 'Accueil'

@app.route('/jeu')
def jeu():
    return 'Jeux'


if __name__ == '__main__':
    app.run()
