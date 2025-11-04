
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
