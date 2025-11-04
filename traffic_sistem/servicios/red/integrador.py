"""
Archivo integrador generado automaticamente
Directorio: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/servicios/red
Fecha: 2025-11-04 17:17:48
Total de archivos integrados: 1
"""

# ================================================================================
# ARCHIVO 1/1: road_network_service.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/servicios/red/road_network_service.py
# ================================================================================


from traffic_sistem.entidades.via import Via
from traffic_sistem.entidades.interseccion import Interseccion
from traffic_sistem.entidades.semaforo import Semaforo

class RoadNetworkService:
    def __init__(self):
        self.vias = {}
        self.intersecciones = {}

    def crear_via(self, id, longitud_m, capacidad, vel_max_kmh):
        v = Via(id=id, longitud_m=longitud_m, capacidad_vehiculos=capacidad, vel_max_kmh=vel_max_kmh)
        self.vias[id] = v
        return v

    def crear_interseccion(self, id, coords=(0,0)):
        inter = Interseccion(id=id, coords=coords)
        self.intersecciones[id] = inter
        return inter

    def unir(self, via_origen_id, via_dest_id):
        # placeholder for graph linkage
        pass

    def obtener_via(self, id):
        return self.vias.get(id)


