from .strategie_tri import StrategieTri

class TriParNom(StrategieTri):
    def trier(self, produits): 
        return sorted(produits, key=lambda p: p.nom.lower()) # retourne la liste de produits en ordre alphabetique (sans tenir compte des majuscules)

