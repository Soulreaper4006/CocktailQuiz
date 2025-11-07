from flask import Flask, render_template, request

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

@app.route('/')
def hello_world():  # put application's code here
    return render_template('index.html')

@app.route('/aclool')
def alcool():
    return "page alcool"

@app.route('/sansalcool')
def sans_alcool():
    return "page sans alcool"

if __name__ == "__main__":
    app.run(True)
