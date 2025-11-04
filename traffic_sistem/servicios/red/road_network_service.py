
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
