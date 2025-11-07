from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def hello_world():  # put application's code here
    return render_template('index.html')

@app.route('/aclool')
def alcool():
    return "page alcool"

@app.route('/sansalcool')
def sans_alcool():
    return "page sans alcool"


if __name__ == '__main__':
    app.run()
