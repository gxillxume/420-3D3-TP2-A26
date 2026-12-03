from .composant import Composant

class Feuille(Composant):
    """Classe qui représente un seul produit sans enfant."""

    def prix_brut(self):
        return self.prix

    def nb_items(self):
        return 1

    def est_bundle(self):
        return False