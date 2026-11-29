from .strategie_tri import StrategieTri

class TriParPopularite(StrategieTri):
    def trier(self, produits): 
        return sorted(produits, key=lambda p: p.nb_ventes, reverse=True)