"""
Archivo integrador generado automaticamente
Directorio: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/singleton
Fecha: 2025-11-04 17:17:48
Total de archivos integrados: 1
"""

# ================================================================================
# ARCHIVO 1/1: traffic_registry.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/singleton/traffic_registry.py
# ================================================================================


import threading
class TrafficRegistry:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._init()
        return cls._instance

    def _init(self):
        self.scenarios = {}
        self.metrics = {}


