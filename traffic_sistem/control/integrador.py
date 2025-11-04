"""
Archivo integrador generado automaticamente
Directorio: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/control
Fecha: 2025-11-04 17:17:48
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/control/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: traffic_controller.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/control/traffic_controller.py
# ================================================================================


from traffic_sistem.servicios.red.road_network_service import RoadNetworkService
from traffic_sistem.patrones.factory.vehiculo_factory import VehiculoFactory
from traffic_sistem.servicios.simulation.simulation_engine import SimulationEngine
from traffic_sistem.patrones.observer.observable import Observer
from traffic_sistem.constantes import VERBOSE
import random

class TrafficController(Observer):
    def __init__(self, road_service):
        self.road_service = road_service
        self.vehicles = []
        self.semaforos = []
        self.metrics_service = None
        self._tick_count = 0

    def registrar_semaforo(self, sem):
        self.semaforos.append(sem)
        sem.start()

    def add_vehicle(self, veh):
        self.vehicles.append(veh)
        # register vehicle on first via
        first_via = self.road_service.obtener_via(veh.ruta[0])
        if first_via:
            try:
                first_via.agregar_vehiculo(veh.id)
            except Exception as e:
                print(f"[Controller] No se pudo añadir veh {veh.id} a via {first_via.id}: {e}")

    def snapshot_states(self):
        # backup semaforo states (type names)
        return [s.get_state_name() for s in self.semaforos]

    def restore_snapshot(self, snapshot):
        # naive restore: set all to Rojo or Verde depending on name
        for sem, name in zip(self.semaforos, snapshot):
            # attempt to set to a state by name (string)
            # this is a demo; actual set_state requires state objects
            print(f"[Controller] Restaurando semáforo {sem.id} a estado {name}")

    def preempt_for_ambulance(self, veh_id):
        if VERBOSE:
            print(f"[Controller] Preempt: priorizando vehículo {veh_id} (todas las vías a verde momentáneamente)")
        # naive behavior: print message; real logic would change states

    def actualizar(self, evento):
        # Observer callback from sensors
        if VERBOSE:
            print(f"[Controller] Evento recibido: {evento}")

    def tick(self):
        # called each simulation tick: move some vehicles randomly
        self._tick_count += 1
        if VERBOSE:
            print(f"[Controller] Tick {self._tick_count} - moviendo vehículos")
        to_remove = []
        for v in list(self.vehicles):
            moved = v.avanzar()
            if not moved:
                # arrived => remove from network
                # remove from last via if present
                last_via = self.road_service.obtener_via(v.ruta[-1])
                if last_via:
                    last_via.remover_vehiculo(v.id)
                to_remove.append(v)
        for v in to_remove:
            try:
                self.vehicles.remove(v)
            except ValueError:
                pass
        # continue simulation while there are vehicles or ticks less than some value
        return self._tick_count < 100 and (len(self.vehicles) > 0 or self._tick_count < 5)



