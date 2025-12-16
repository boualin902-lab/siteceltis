from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/apropos")
def apropos():
    return render_template("apropos.html")

@app.route("/conclusion")
def conclusion():
    return render_template("conclusion.html")

@app.route("/references")
def references():
    return render_template("references.html")

@app.route("/presentation")
def presentation():
    return render_template("presentation.html")

@app.route("/bibliographie")
def bibliographie():
    return render_template("bibliographie.html")

@app.route("/methodes")
def methodes():
    return render_template("methodes.html")

@app.route("/resultats")
@app.route("/resultat")
def resultats():
    return render_template("resultats.html")



if __name__ == "__main__":
    app.run(debug=True)
