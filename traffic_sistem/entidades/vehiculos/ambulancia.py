
from .vehiculo import Vehiculo
class Ambulancia(Vehiculo):
    def __init__(self, ruta, vel_objetivo_kmh=70.0):
        super().__init__(tipo="Ambulancia", ruta=ruta, vel_objetivo_kmh=vel_objetivo_kmh)
