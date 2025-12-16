from flask import Flask, render_template
import os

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

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
