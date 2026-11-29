from flask import Flask, render_template, request
from catalogue import Catalogue

from strategie.tri.tri_par_nom import TriParNom
from strategie.tri.tri_par_prix import TriParPrix
from strategie.tri.tri_par_popularite import TriParPopularite
from strategie.affichage.affichage_compact import AffichageCompact
from strategie.affichage.affichage_details import AffichageDetails

app = Flask(__name__)
catalogue = Catalogue("data/catalogue.json")


@app.route("/")
def index():
    tri = request.args.get("tri", "nom")
    affichage = request.args.get("affichage", "compact")

    # ===== AJOUTER DU CODE ICI POUR INSTANCIER VOS STRATÉGIES APRÈS LE REFACTORING =====

    strategies_tri = {
        "nom": TriParNom(),
        "prix": TriParPrix(),
        "popularite": TriParPopularite(),
    }
    tri_choisi = strategies_tri.get(tri, strategies_tri["nom"])

    strategies_affichage = {
        "compact": AffichageCompact(),
        "detaille": AffichageDetails(),
    }
    affichage_choisi = strategies_affichage.get(affichage, strategies_affichage["compact"])

    produits = catalogue.afficher_produits(tri_choisi, affichage_choisi)

    return render_template(
        "catalogue.html",
        produits=produits,
        tri_actif=tri,
        affichage_actif=affichage,
    )


@app.route("/produit/<int:id>")
def detail(id: int):
    produit = catalogue.obtenir(id)
    if produit is None:
        return "Produit introuvable", 404

    return render_template("produit.html", produit=produit)


if __name__ == "__main__":
    app.run(debug=True)
