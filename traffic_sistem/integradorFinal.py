"""
INTEGRADOR FINAL - CONSOLIDACION COMPLETA DEL PROYECTO
============================================================================
Directorio raiz: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem
Fecha de generacion: 2025-11-04 17:17:48
Total de archivos integrados: 32
Total de directorios procesados: 17
============================================================================
"""

# ==============================================================================
# TABLA DE CONTENIDOS
# ==============================================================================

# DIRECTORIO: .
#   1. __init__.py
#   2. constantes.py
#
# DIRECTORIO: control
#   3. __init__.py
#   4. traffic_controller.py
#
# DIRECTORIO: entidades
#   5. __init__.py
#   6. interseccion.py
#   7. semaforo.py
#   8. via.py
#
# DIRECTORIO: entidades/vehiculos
#   9. __init__.py
#   10. ambulancia.py
#   11. auto.py
#   12. bus.py
#   13. camion.py
#   14. vehiculo.py
#
# DIRECTORIO: patrones
#   15. __init__.py
#
# DIRECTORIO: patrones/command
#   16. command.py
#   17. emergency_preempt_command.py
#
# DIRECTORIO: patrones/facade
#   18. traffic_control_facade.py
#
# DIRECTORIO: patrones/factory
#   19. vehiculo_factory.py
#
# DIRECTORIO: patrones/mediator
#   20. corridor_mediator.py
#
# DIRECTORIO: patrones/observer
#   21. observable.py
#   22. observer.py
#
# DIRECTORIO: patrones/singleton
#   23. traffic_registry.py
#
# DIRECTORIO: patrones/state
#   24. semaforo_state.py
#
# DIRECTORIO: patrones/strategy
#   25. driving_strategy.py
#   26. routing_strategy.py
#
# DIRECTORIO: sensores
#   27. __init__.py
#   28. flow_sensor.py
#   29. occupancy_sensor.py
#
# DIRECTORIO: servicios
#   30. metrics_service.py
#
# DIRECTORIO: servicios/red
#   31. road_network_service.py
#
# DIRECTORIO: servicios/simulation
#   32. simulation_engine.py
#



################################################################################
# DIRECTORIO: .
################################################################################

# ==============================================================================
# ARCHIVO 1/32: __init__.py
# Directorio: .
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/__init__.py
# ==============================================================================

'''PythonTrafficSim package'''

# ==============================================================================
# ARCHIVO 2/32: constantes.py
# Directorio: .
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/constantes.py
# ==============================================================================


SIMULATION_TICK = 1.0  # seconds per tick
SIMULATION_DURATION = 20  # seconds default
VERBOSE = True



################################################################################
# DIRECTORIO: control
################################################################################

# ==============================================================================
# ARCHIVO 3/32: __init__.py
# Directorio: control
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/control/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 4/32: traffic_controller.py
# Directorio: control
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/control/traffic_controller.py
# ==============================================================================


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




################################################################################
# DIRECTORIO: entidades
################################################################################

# ==============================================================================
# ARCHIVO 5/32: __init__.py
# Directorio: entidades
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 6/32: interseccion.py
# Directorio: entidades
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/interseccion.py
# ==============================================================================


from dataclasses import dataclass, field
from typing import List
from .semaforo import Semaforo

@dataclass
class Interseccion:
    id: str
    coords: tuple
    semaforos: List[Semaforo] = field(default_factory=list)

    def anexar_semaforo(self, semaforo: Semaforo):
        self.semaforos.append(semaforo)


# ==============================================================================
# ARCHIVO 7/32: semaforo.py
# Directorio: entidades
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/semaforo.py
# ==============================================================================


import threading, time
from typing import Optional
from traffic_sistem.patrones.state.semaforo_state import VerdeState, RojoState, AmarilloState, IntermitenteState
from traffic_sistem.constantes import VERBOSE

class Semaforo:
    def __init__(self, id: str, ciclo: dict = None):
        self.id = id
        self._state = RojoState(self)
        # ciclo: dict with durations in seconds
        self.ciclo = ciclo or {"verde": 10, "amarillo": 3, "rojo": 7}
        self._lock = threading.Lock()
        self._running = False

    def set_state(self, state):
        with self._lock:
            self._state = state

    def get_state_name(self):
        return type(self._state).__name__.replace("State", "").upper()

    def start(self):
        self._running = True
        t = threading.Thread(target=self._run_loop, daemon=True)
        t.start()

    def stop(self):
        self._running = False

    def _run_loop(self):
        # simple loop: cycle through states using the state transitions
        while self._running:
            duration = self._state.duracion_actual()
            if VERBOSE:
                print(f"[Semáforo {self.id}] Estado -> {self.get_state_name()} (dur={duration}s)")
            time.sleep(duration)
            self._state.siguiente()


# ==============================================================================
# ARCHIVO 8/32: via.py
# Directorio: entidades
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/via.py
# ==============================================================================


from dataclasses import dataclass, field
from typing import List

@dataclass
class Via:
    id: str
    longitud_m: float
    capacidad_vehiculos: int
    vel_max_kmh: float
    vehiculos_actuales: List[int] = field(default_factory=list)

    def ocupacion(self) -> float:
        if self.capacidad_vehiculos == 0:
            return 0.0
        return len(self.vehiculos_actuales) / self.capacidad_vehiculos * 100.0

    def agregar_vehiculo(self, vehiculo_id: int):
        if len(self.vehiculos_actuales) < self.capacidad_vehiculos:
            self.vehiculos_actuales.append(vehiculo_id)
        else:
            raise ValueError("Via saturada")

    def remover_vehiculo(self, vehiculo_id: int):
        try:
            self.vehiculos_actuales.remove(vehiculo_id)
        except ValueError:
            pass



################################################################################
# DIRECTORIO: entidades/vehiculos
################################################################################

# ==============================================================================
# ARCHIVO 9/32: __init__.py
# Directorio: entidades/vehiculos
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/vehiculos/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 10/32: ambulancia.py
# Directorio: entidades/vehiculos
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/vehiculos/ambulancia.py
# ==============================================================================


from .vehiculo import Vehiculo
class Ambulancia(Vehiculo):
    def __init__(self, ruta, vel_objetivo_kmh=70.0):
        super().__init__(tipo="Ambulancia", ruta=ruta, vel_objetivo_kmh=vel_objetivo_kmh)


# ==============================================================================
# ARCHIVO 11/32: auto.py
# Directorio: entidades/vehiculos
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/vehiculos/auto.py
# ==============================================================================


from .vehiculo import Vehiculo
class Auto(Vehiculo):
    def __init__(self, ruta, vel_objetivo_kmh=50.0):
        super().__init__(tipo="Auto", ruta=ruta, vel_objetivo_kmh=vel_objetivo_kmh)


# ==============================================================================
# ARCHIVO 12/32: bus.py
# Directorio: entidades/vehiculos
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/vehiculos/bus.py
# ==============================================================================


from .vehiculo import Vehiculo
class Bus(Vehiculo):
    def __init__(self, ruta, vel_objetivo_kmh=30.0):
        super().__init__(tipo="Bus", ruta=ruta, vel_objetivo_kmh=vel_objetivo_kmh)


# ==============================================================================
# ARCHIVO 13/32: camion.py
# Directorio: entidades/vehiculos
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/vehiculos/camion.py
# ==============================================================================


from .vehiculo import Vehiculo
class Camion(Vehiculo):
    def __init__(self, ruta, vel_objetivo_kmh=35.0):
        super().__init__(tipo="Camion", ruta=ruta, vel_objetivo_kmh=vel_objetivo_kmh)


# ==============================================================================
# ARCHIVO 14/32: vehiculo.py
# Directorio: entidades/vehiculos
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/entidades/vehiculos/vehiculo.py
# ==============================================================================


from dataclasses import dataclass, field
from typing import List, Optional
import itertools
from traffic_sistem.constantes import VERBOSE

_id_iter = itertools.count(1)

@dataclass
class Vehiculo:
    tipo: str
    ruta: List[str]  # list of via ids for simplicity
    vel_objetivo_kmh: float = 40.0
    id: int = field(default_factory=lambda: next(_id_iter))
    posicion_idx: int = 0
    velocidad_actual_kmh: float = 0.0
    driving_strategy = None  # strategy injected

    def avanzar(self):
        old = self.posicion_idx
        if self.posicion_idx < len(self.ruta) - 1:
            self.posicion_idx += 1
            if VERBOSE:
                print(f"[Vehículo {self.id} | {self.tipo}] avanzó de {old} a {self.posicion_idx} (ruta: {self.ruta})")
            return True
        else:
            if VERBOSE:
                print(f"[Vehículo {self.id} | {self.tipo}] llegó a su destino.")
            return False



################################################################################
# DIRECTORIO: patrones
################################################################################

# ==============================================================================
# ARCHIVO 15/32: __init__.py
# Directorio: patrones
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: patrones/command
################################################################################

# ==============================================================================
# ARCHIVO 16/32: command.py
# Directorio: patrones/command
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/command/command.py
# ==============================================================================


class Command:
    def execute(self): raise NotImplementedError
    def undo(self): raise NotImplementedError


# ==============================================================================
# ARCHIVO 17/32: emergency_preempt_command.py
# Directorio: patrones/command
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/command/emergency_preempt_command.py
# ==============================================================================


from .command import Command
from traffic_sistem.constantes import VERBOSE

class EmergencyPreemptCommand(Command):
    def __init__(self, controlador, vehiculo_id):
        self.controlador = controlador
        self.vehiculo_id = vehiculo_id
        self._backup = None

    def execute(self):
        # simplistic: set all semáforos to green for corridor (demo)
        if VERBOSE:
            print(f"[Command] Ejecutando EmergencyPreempt para veh {self.vehiculo_id}")
        self._backup = self.controlador.snapshot_states()
        self.controlador.preempt_for_ambulance(self.vehiculo_id)

    def undo(self):
        if VERBOSE:
            print(f"[Command] Revirtiendo EmergencyPreempt para veh {self.vehiculo_id}")
        if self._backup is not None:
            self.controlador.restore_snapshot(self._backup)



################################################################################
# DIRECTORIO: patrones/facade
################################################################################

# ==============================================================================
# ARCHIVO 18/32: traffic_control_facade.py
# Directorio: patrones/facade
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/facade/traffic_control_facade.py
# ==============================================================================


class TrafficControlFacade:
    def __init__(self, controlador):
        self.controlador = controlador

    def ejecutar_comando(self, comando):
        comando.execute()

    def activar_modo(self, modo_name):
        print(f"[Facade] Activando modo: {modo_name}")
        # placeholder for mode activation

    def obtener_metricas(self):
        return self.controlador.metrics_service.resumen()



################################################################################
# DIRECTORIO: patrones/factory
################################################################################

# ==============================================================================
# ARCHIVO 19/32: vehiculo_factory.py
# Directorio: patrones/factory
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/factory/vehiculo_factory.py
# ==============================================================================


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



################################################################################
# DIRECTORIO: patrones/mediator
################################################################################

# ==============================================================================
# ARCHIVO 20/32: corridor_mediator.py
# Directorio: patrones/mediator
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/mediator/corridor_mediator.py
# ==============================================================================


class CorridorMediator:
    def __init__(self, semaforos):
        self.semaforos = semaforos

    def green_wave(self, offset_seconds=2):
        # very simple: stagger start times by offset
        for idx, s in enumerate(self.semaforos):
            # not enforcing timing, just print plan
            print(f"[Mediator] Planificando GreenWave: Semáforo {s.id} offset {idx * offset_seconds}s")



################################################################################
# DIRECTORIO: patrones/observer
################################################################################

# ==============================================================================
# ARCHIVO 21/32: observable.py
# Directorio: patrones/observer
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/observer/observable.py
# ==============================================================================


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


# ==============================================================================
# ARCHIVO 22/32: observer.py
# Directorio: patrones/observer
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/observer/observer.py
# ==============================================================================


class ObserverBase:
    def actualizar(self, evento):
        raise NotImplementedError



################################################################################
# DIRECTORIO: patrones/singleton
################################################################################

# ==============================================================================
# ARCHIVO 23/32: traffic_registry.py
# Directorio: patrones/singleton
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/singleton/traffic_registry.py
# ==============================================================================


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



################################################################################
# DIRECTORIO: patrones/state
################################################################################

# ==============================================================================
# ARCHIVO 24/32: semaforo_state.py
# Directorio: patrones/state
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/state/semaforo_state.py
# ==============================================================================


from abc import ABC, abstractmethod
from traffic_sistem.constantes import VERBOSE

class SemaforoState(ABC):
    def __init__(self, semaforo):
        self.semaforo = semaforo

    @abstractmethod
    def siguiente(self): pass

    @abstractmethod
    def duracion_actual(self) -> int: pass

class VerdeState(SemaforoState):
    def siguiente(self):
        # move to amarillo
        self.semaforo.set_state(AmarilloState(self.semaforo))
    def duracion_actual(self):
        return self.semaforo.ciclo.get("verde", 10)

class AmarilloState(SemaforoState):
    def siguiente(self):
        self.semaforo.set_state(RojoState(self.semaforo))
    def duracion_actual(self):
        return self.semaforo.ciclo.get("amarillo", 3)

class RojoState(SemaforoState):
    def siguiente(self):
        self.semaforo.set_state(VerdeState(self.semaforo))
    def duracion_actual(self):
        return self.semaforo.ciclo.get("rojo", 7)

class IntermitenteState(SemaforoState):
    def siguiente(self):
        # toggle between intermitent and rojo
        self.semaforo.set_state(RojoState(self.semaforo))
    def duracion_actual(self):
        return 1



################################################################################
# DIRECTORIO: patrones/strategy
################################################################################

# ==============================================================================
# ARCHIVO 25/32: driving_strategy.py
# Directorio: patrones/strategy
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/strategy/driving_strategy.py
# ==============================================================================


from abc import ABC, abstractmethod

class DrivingStrategy(ABC):
    @abstractmethod
    def acelerar(self, vehiculo): pass

class ConservadoraStrategy(DrivingStrategy):
    def acelerar(self, vehiculo):
        vehiculo.velocidad_actual_kmh = min(vehiculo.vel_objetivo_kmh, vehiculo.velocidad_actual_kmh + 5)

class AgresivaStrategy(DrivingStrategy):
    def acelerar(self, vehiculo):
        vehiculo.velocidad_actual_kmh = min(vehiculo.vel_objetivo_kmh * 1.2, vehiculo.velocidad_actual_kmh + 12)


# ==============================================================================
# ARCHIVO 26/32: routing_strategy.py
# Directorio: patrones/strategy
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/strategy/routing_strategy.py
# ==============================================================================


from abc import ABC, abstractmethod

class RoutingStrategy(ABC):
    @abstractmethod
    def calcular_ruta(self, origen, destino, red):
        pass

class ShortestPathStrategy(RoutingStrategy):
    def calcular_ruta(self, origen, destino, red):
        # Simplified: return list of via ids by naive logic (placeholder)
        # In real system would run Dijkstra or A*
        if origen == destino:
            return [origen]
        return [origen, 'C', destino]



################################################################################
# DIRECTORIO: sensores
################################################################################

# ==============================================================================
# ARCHIVO 27/32: __init__.py
# Directorio: sensores
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/sensores/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 28/32: flow_sensor.py
# Directorio: sensores
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/sensores/flow_sensor.py
# ==============================================================================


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


# ==============================================================================
# ARCHIVO 29/32: occupancy_sensor.py
# Directorio: sensores
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/sensores/occupancy_sensor.py
# ==============================================================================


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



################################################################################
# DIRECTORIO: servicios
################################################################################

# ==============================================================================
# ARCHIVO 30/32: metrics_service.py
# Directorio: servicios
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/servicios/metrics_service.py
# ==============================================================================


class MetricsService:
    def __init__(self):
        self.events = []

    def registrar(self, evento):
        self.events.append(evento)

    def resumen(self):
        total = len(self.events)
        return {'events': total, 'last': self.events[-1] if self.events else None}



################################################################################
# DIRECTORIO: servicios/red
################################################################################

# ==============================================================================
# ARCHIVO 31/32: road_network_service.py
# Directorio: servicios/red
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/servicios/red/road_network_service.py
# ==============================================================================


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



################################################################################
# DIRECTORIO: servicios/simulation
################################################################################

# ==============================================================================
# ARCHIVO 32/32: simulation_engine.py
# Directorio: servicios/simulation
# Ruta completa: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/servicios/simulation/simulation_engine.py
# ==============================================================================


import time, threading
from traffic_sistem.constantes import SIMULATION_TICK, SIMULATION_DURATION, VERBOSE
from traffic_sistem.servicios.metrics_service import MetricsService

class SimulationEngine:
    def __init__(self, controlador):
        self.controlador = controlador
        self._running = False
        self.metrics = MetricsService()

    def run(self, duration_seconds=None):
        duration = duration_seconds or SIMULATION_DURATION
        if VERBOSE:
            print(f"[SimEngine] Iniciando simulación por {duration}s (tick={SIMULATION_TICK}s)")
        t0 = time.time()
        end = t0 + duration
        tick = 0
        while time.time() < end:
            if not self.controlador.tick():
                break
            tick += 1
            time.sleep(SIMULATION_TICK)
        if VERBOSE:
            print("[SimEngine] Simulación finalizada")
        return self.metrics



################################################################################
# FIN DEL INTEGRADOR FINAL
# Total de archivos: 32
# Generado: 2025-11-04 17:17:48
################################################################################
