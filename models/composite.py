from .composant import Composant

class Composite(Composant):
    """Classe pouvant contenir des produits ou d'autres composites(Bundles)."""

    def __init__(self, id: int, nom: str, description: str, prix: float,
                 nb_ventes: int, image_url: str, rabais=0.0):
        super().__init__(id, nom, description, prix, nb_ventes, image_url)
        self.rabais = rabais
        self.enfants = []

    def ajouter(self, enfant):
        self.enfants.append(enfant)

    def retirer(self, enfant):
        self.enfants.remove(enfant)
    
    def prix_brut(self):
        total = 0.0
        for enfant in self.enfants:
            total += enfant.prix_brut()
        return total * (1 - self.rabais)

    def nb_items(self):
        total = 0
        for enfant in self.enfants:
            total += enfant.nb_items()
        return total

    def est_bundle(self):
        return True