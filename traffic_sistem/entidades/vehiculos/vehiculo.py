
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
