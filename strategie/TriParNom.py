from StrategieTri import StrategieTri
class TriParnom(StrategieTri):
    def trier(self, produits): 
        return sorted(produits, key=lambda p: p.nom.lower())

