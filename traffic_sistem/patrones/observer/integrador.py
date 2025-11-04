"""
Archivo integrador generado automaticamente
Directorio: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/observer
Fecha: 2025-11-04 17:17:48
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: observable.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/observer/observable.py
# ================================================================================


from typing import List, Protocol, Any
import threading

class Observer(Protocol):
    def actualizar(self, evento: Any): ...

class Observable:
    def __init__(self):
        self._observers: List[Observer] = []
        self._lock = threading.Lock()

    def agregar_observador(self, o: Observer):
        with self._lock:
            self._observers.append(o)

    def notificar(self, evento):
        with self._lock:
            observers = list(self._observers)
        for o in observers:
            try:
                o.actualizar(evento)
            except Exception as e:
                print(f"Error notifying observer: {e}")


# ================================================================================
# ARCHIVO 2/2: observer.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/observer/observer.py
# ================================================================================


class ObserverBase:
    def actualizar(self, evento):
        raise NotImplementedError


