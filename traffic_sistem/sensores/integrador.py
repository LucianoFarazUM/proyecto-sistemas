"""
Archivo integrador generado automaticamente
Directorio: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/sensores
Fecha: 2025-11-04 17:17:48
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/sensores/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: flow_sensor.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/sensores/flow_sensor.py
# ================================================================================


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


# ================================================================================
# ARCHIVO 3/3: occupancy_sensor.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/sensores/occupancy_sensor.py
# ================================================================================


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


