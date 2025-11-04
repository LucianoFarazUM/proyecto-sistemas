
import threading, time, random
from traffic_sistem.patrones.observer.observable import Observable
from traffic_sistem.constantes import SIMULATION_TICK, VERBOSE

class FlowSensor(Observable):
    def __init__(self, via):
        super().__init__()
        self.via = via
        self._running = False

    def start(self):
        self._running = True
        threading.Thread(target=self._loop, daemon=True).start()

    def stop(self):
        self._running = False

    def _loop(self):
        while self._running:
            lectura = len(self.via.vehiculos_actuales)  # simple: vehicles count
            if VERBOSE:
                print(f"[Sensor Flow] Via {self.via.id} -> flujo={lectura} vehiculos")
            self.notificar({'via': self.via.id, 'flow': lectura})
            time.sleep(SIMULATION_TICK)
