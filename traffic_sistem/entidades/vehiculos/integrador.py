"""
Archivo integrador generado automaticamente
Directorio: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/vehiculos
Fecha: 2025-11-04 17:17:48
Total de archivos integrados: 6
"""

# ================================================================================
# ARCHIVO 1/6: __init__.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/vehiculos/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/6: ambulancia.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/vehiculos/ambulancia.py
# ================================================================================


from .vehiculo import Vehiculo
class Ambulancia(Vehiculo):
    def __init__(self, ruta, vel_objetivo_kmh=70.0):
        super().__init__(tipo="Ambulancia", ruta=ruta, vel_objetivo_kmh=vel_objetivo_kmh)


# ================================================================================
# ARCHIVO 3/6: auto.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/vehiculos/auto.py
# ================================================================================


from .vehiculo import Vehiculo
class Auto(Vehiculo):
    def __init__(self, ruta, vel_objetivo_kmh=50.0):
        super().__init__(tipo="Auto", ruta=ruta, vel_objetivo_kmh=vel_objetivo_kmh)


# ================================================================================
# ARCHIVO 4/6: bus.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/vehiculos/bus.py
# ================================================================================


from .vehiculo import Vehiculo
class Bus(Vehiculo):
    def __init__(self, ruta, vel_objetivo_kmh=30.0):
        super().__init__(tipo="Bus", ruta=ruta, vel_objetivo_kmh=vel_objetivo_kmh)


# ================================================================================
# ARCHIVO 5/6: camion.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/vehiculos/camion.py
# ================================================================================


from .vehiculo import Vehiculo
class Camion(Vehiculo):
    def __init__(self, ruta, vel_objetivo_kmh=35.0):
        super().__init__(tipo="Camion", ruta=ruta, vel_objetivo_kmh=vel_objetivo_kmh)


# ================================================================================
# ARCHIVO 6/6: vehiculo.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/vehiculos/vehiculo.py
# ================================================================================


from dataclasses import dataclass, field
from typing import List, Optional
import itertools
from traffic_sistem.constantes import VERBOSE

_id_iter = itertools.count(1)

@dataclass
class Vehiculo:
    tipo: str
    ruta: List[str]  # list of via ids for simplicity
    vel_objetivo_kmh: float = 40.0
    id: int = field(default_factory=lambda: next(_id_iter))
    posicion_idx: int = 0
    velocidad_actual_kmh: float = 0.0
    driving_strategy = None  # strategy injected

    def avanzar(self):
        old = self.posicion_idx
        if self.posicion_idx < len(self.ruta) - 1:
            self.posicion_idx += 1
            if VERBOSE:
                print(f"[Vehículo {self.id} | {self.tipo}] avanzó de {old} a {self.posicion_idx} (ruta: {self.ruta})")
            return True
        else:
            if VERBOSE:
                print(f"[Vehículo {self.id} | {self.tipo}] llegó a su destino.")
            return False


