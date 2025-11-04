
from abc import ABC, abstractmethod

class RoutingStrategy(ABC):
    @abstractmethod
    def calcular_ruta(self, origen, destino, red):
        pass

class ShortestPathStrategy(RoutingStrategy):
    def calcular_ruta(self, origen, destino, red):
        # Simplified: return list of via ids by naive logic (placeholder)
        # In real system would run Dijkstra or A*
        if origen == destino:
            return [origen]
        return [origen, 'C', destino]
