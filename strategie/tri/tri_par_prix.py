from .strategie_tri import StrategieTri

class TriParPrix(StrategieTri):
    def trier(self, produits): 
        return sorted(produits, key=lambda p: p.prix_total()) # elle trie les produits selon leur prix total du plus petit au plus grand