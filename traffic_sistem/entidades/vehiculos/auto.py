
from .vehiculo import Vehiculo
class Auto(Vehiculo):
    def __init__(self, ruta, vel_objetivo_kmh=50.0):
        super().__init__(tipo="Auto", ruta=ruta, vel_objetivo_kmh=vel_objetivo_kmh)
