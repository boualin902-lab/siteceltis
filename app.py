from flask import Flask, render_template
import os

print("DOSSIER ACTUEL :", os.getcwd())
print("CONTENU :", os.listdir())

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates",
    static_url_path="/static"
)

@app.route("/")
def index():
    return render_template("index.html")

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
def resultats():
    return render_template("resultats.html")

@app.route("/conclusion")
def conclusion():
    return render_template("conclusion.html")

@app.route("/apropos")
def apropos():
    return render_template("apropos.html")

@app.route("/references")
def references():
    return render_template("references.html")

if __name__ == "__main__":
   app.run(host="0.0.0.0", port=10000)

