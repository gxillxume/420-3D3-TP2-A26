from abc import ABC, abstractmethod
class StrategieAffichage(ABC):
    @abstractmethod 
    def formater(self, produits): 
        pass 