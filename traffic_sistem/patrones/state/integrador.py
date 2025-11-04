"""
Archivo integrador generado automaticamente
Directorio: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/state
Fecha: 2025-11-04 17:17:48
Total de archivos integrados: 1
"""

# ================================================================================
# ARCHIVO 1/1: semaforo_state.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/state/semaforo_state.py
# ================================================================================


from abc import ABC, abstractmethod
from traffic_sistem.constantes import VERBOSE

class SemaforoState(ABC):
    def __init__(self, semaforo):
        self.semaforo = semaforo

    @abstractmethod
    def siguiente(self): pass

    @abstractmethod
    def duracion_actual(self) -> int: pass

class VerdeState(SemaforoState):
    def siguiente(self):
        # move to amarillo
        self.semaforo.set_state(AmarilloState(self.semaforo))
    def duracion_actual(self):
        return self.semaforo.ciclo.get("verde", 10)

class AmarilloState(SemaforoState):
    def siguiente(self):
        self.semaforo.set_state(RojoState(self.semaforo))
    def duracion_actual(self):
        return self.semaforo.ciclo.get("amarillo", 3)

class RojoState(SemaforoState):
    def siguiente(self):
        self.semaforo.set_state(VerdeState(self.semaforo))
    def duracion_actual(self):
        return self.semaforo.ciclo.get("rojo", 7)

class IntermitenteState(SemaforoState):
    def siguiente(self):
        # toggle between intermitent and rojo
        self.semaforo.set_state(RojoState(self.semaforo))
    def duracion_actual(self):
        return 1


