"""
Archivo integrador generado automaticamente
Directorio: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades
Fecha: 2025-11-04 17:17:48
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: interseccion.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/interseccion.py
# ================================================================================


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


# ================================================================================
# ARCHIVO 3/4: semaforo.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/semaforo.py
# ================================================================================


import threading, time
from typing import Optional
from traffic_sistem.patrones.state.semaforo_state import VerdeState, RojoState, AmarilloState, IntermitenteState
from traffic_sistem.constantes import VERBOSE

class Semaforo:
    def __init__(self, id: str, ciclo: dict = None):
        self.id = id
        self._state = RojoState(self)
        # ciclo: dict with durations in seconds
        self.ciclo = ciclo or {"verde": 10, "amarillo": 3, "rojo": 7}
        self._lock = threading.Lock()
        self._running = False

    def set_state(self, state):
        with self._lock:
            self._state = state

    def get_state_name(self):
        return type(self._state).__name__.replace("State", "").upper()

    def start(self):
        self._running = True
        t = threading.Thread(target=self._run_loop, daemon=True)
        t.start()

    def stop(self):
        self._running = False

    def _run_loop(self):
        # simple loop: cycle through states using the state transitions
        while self._running:
            duration = self._state.duracion_actual()
            if VERBOSE:
                print(f"[Semáforo {self.id}] Estado -> {self.get_state_name()} (dur={duration}s)")
            time.sleep(duration)
            self._state.siguiente()


# ================================================================================
# ARCHIVO 4/4: via.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/via.py
# ================================================================================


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


