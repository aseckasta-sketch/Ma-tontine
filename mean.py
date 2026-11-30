from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_connexion():
    connexion = sqlite3.connect("base_tontine.db")
    connexion.execute("PRAGMA foreign_keys = ON")
    return connexion

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ajouter", methods=["GET", "POST"])
def ajouter_membre():
    if request.method == "POST":
        with get_connexion() as connexion:
            connexion.execute(
                """INSERT INTO membres(prenom, nom, numero_telephone, adresse)
                   VALUES(:prenom, :nom, :numero_telephone, :adresse)""",
                dict(request.form))
        return redirect(url_for("afficher_liste_membres"))
    return render_template("ajouter.html")

@app.route("/versement", methods=["GET", "POST"])
def enregistrer_versement():
    with get_connexion() as connexion:
        if request.method == "POST":
            connexion.execute(
                """INSERT INTO versement(num_membre, num_tour, montant)
                   VALUES(:num_membre, :num_tour, :montant)""",
                dict(request.form))
            return redirect(url_for("index"))
        membres = connexion.execute("SELECT * FROM membres").fetchall()
        tours = connexion.execute("SELECT * FROM tour").fetchall()
    return render_template("versement.html", membres=membres, tours=tours)

@app.route("/liste_membres")
def afficher_liste_membres():
    with get_connexion() as connexion:
        membres = connexion.execute("SELECT prenom, nom, numero_telephone FROM membres").fetchall()
    return render_template("liste_membres.html", membres=membres)

@app.route("/liste_tours")
def afficher_liste_tours():
    with get_connexion() as connexion:
        tours = connexion.execute("SELECT * FROM tour").fetchall()
    return render_template("liste_tours.html", tours=tours)

if __name__ == "__main__":
    app.run(debug=True)