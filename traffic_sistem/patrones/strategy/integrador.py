"""
Archivo integrador generado automaticamente
Directorio: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/strategy
Fecha: 2025-11-04 17:17:48
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: driving_strategy.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/strategy/driving_strategy.py
# ================================================================================


from abc import ABC, abstractmethod

class DrivingStrategy(ABC):
    @abstractmethod
    def acelerar(self, vehiculo): pass

class ConservadoraStrategy(DrivingStrategy):
    def acelerar(self, vehiculo):
        vehiculo.velocidad_actual_kmh = min(vehiculo.vel_objetivo_kmh, vehiculo.velocidad_actual_kmh + 5)

class AgresivaStrategy(DrivingStrategy):
    def acelerar(self, vehiculo):
        vehiculo.velocidad_actual_kmh = min(vehiculo.vel_objetivo_kmh * 1.2, vehiculo.velocidad_actual_kmh + 12)


# ================================================================================
# ARCHIVO 2/2: routing_strategy.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/strategy/routing_strategy.py
# ================================================================================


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


