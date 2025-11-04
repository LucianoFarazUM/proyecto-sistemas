
from dataclasses import dataclass, field
from typing import List
from .semaforo import Semaforo

@dataclass
class Interseccion:
    id: str
    coords: tuple
    semaforos: List[Semaforo] = field(default_factory=list)

    def anexar_semaforo(self, semaforo: Semaforo):
        self.semaforos.append(semaforo)
