from .strategie_affichage import StrategieAffichage
class AffichageCompact(StrategieAffichage):
    def formater(self, produits): 
        resultat = []
        for p in produits:
            resultat.append({
                "id": p.id,
                "nom": p.nom,
                "prix_total": p.prix_total(),
                "image_url": p.image_url,
                "est_bundle": p.est_bundle(),
            })
        return resultat
# affiche une liste de produist de facon compact (sans desc, nb de ventes, nb d'items)
# en prenant leur infomration et en les ajoutant sous forme de dictionnaire au resultat.

                                                                            