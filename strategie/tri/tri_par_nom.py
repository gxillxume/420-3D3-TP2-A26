from .strategie_tri import StrategieTri

class TriParNom(StrategieTri):
    def trier(self, produits): 
        return sorted(produits, key=lambda p: p.nom.lower())

