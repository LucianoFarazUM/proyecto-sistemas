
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
