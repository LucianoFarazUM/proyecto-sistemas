
from .vehiculo import Vehiculo
class Camion(Vehiculo):
    def __init__(self, ruta, vel_objetivo_kmh=35.0):
        super().__init__(tipo="Camion", ruta=ruta, vel_objetivo_kmh=vel_objetivo_kmh)
