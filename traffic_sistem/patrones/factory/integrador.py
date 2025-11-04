"""
Archivo integrador generado automaticamente
Directorio: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/factory
Fecha: 2025-11-04 17:17:48
Total de archivos integrados: 1
"""

# ================================================================================
# ARCHIVO 1/1: vehiculo_factory.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/factory/vehiculo_factory.py
# ================================================================================


from traffic_sistem.entidades.vehiculos.auto import Auto
from traffic_sistem.entidades.vehiculos.bus import Bus
from traffic_sistem.entidades.vehiculos.camion import Camion
from traffic_sistem.entidades.vehiculos.ambulancia import Ambulancia

class VehiculoFactory:
    @staticmethod
    def crear_vehiculo(tipo: str, ruta):
        mapping = {
            "Auto": Auto,
            "Bus": Bus,
            "Camion": Camion,
            "Ambulancia": Ambulancia
        }
        if tipo not in mapping:
            raise ValueError(f"Tipo desconocido: {tipo}")
        return mapping[tipo](ruta)


