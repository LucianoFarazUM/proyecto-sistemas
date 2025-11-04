
import threading, time
from traffic_sistem.patrones.observer.observable import Observable
from traffic_sistem.constantes import SIMULATION_TICK, VERBOSE

class OccupancySensor(Observable):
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
            occ = self.via.ocupacion()
            if VERBOSE:
                print(f"[Sensor Occ] Via {self.via.id} -> ocupacion={occ:.1f}%")
            self.notificar({'via': self.via.id, 'occupancy': occ})
            time.sleep(SIMULATION_TICK * 1.5)
