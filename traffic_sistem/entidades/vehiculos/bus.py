
from .vehiculo import Vehiculo
class Bus(Vehiculo):
    def __init__(self, ruta, vel_objetivo_kmh=30.0):
        super().__init__(tipo="Bus", ruta=ruta, vel_objetivo_kmh=vel_objetivo_kmh)
