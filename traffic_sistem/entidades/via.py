
from dataclasses import dataclass, field
from typing import List

@dataclass
class Via:
    id: str
    longitud_m: float
    capacidad_vehiculos: int
    vel_max_kmh: float
    vehiculos_actuales: List[int] = field(default_factory=list)

    def ocupacion(self) -> float:
        if self.capacidad_vehiculos == 0:
            return 0.0
        return len(self.vehiculos_actuales) / self.capacidad_vehiculos * 100.0

    def agregar_vehiculo(self, vehiculo_id: int):
        if len(self.vehiculos_actuales) < self.capacidad_vehiculos:
            self.vehiculos_actuales.append(vehiculo_id)
        else:
            raise ValueError("Via saturada")

    def remover_vehiculo(self, vehiculo_id: int):
        try:
            self.vehiculos_actuales.remove(vehiculo_id)
        except ValueError:
            pass
