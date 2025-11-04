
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
