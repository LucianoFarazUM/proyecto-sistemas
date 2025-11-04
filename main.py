
from traffic_sistem.servicios.red.road_network_service import RoadNetworkService
from traffic_sistem.control.traffic_controller import TrafficController
from traffic_sistem.patrones.factory.vehiculo_factory import VehiculoFactory
from traffic_sistem.patrones.mediator.corridor_mediator import CorridorMediator
from traffic_sistem.sensores.flow_sensor import FlowSensor
from traffic_sistem.servicios.simulation.simulation_engine import SimulationEngine
from traffic_sistem.entidades.semaforo import Semaforo
from traffic_sistem.constantes import VERBOSE

def crear_escenario_simple():
    road = RoadNetworkService()
    # crear vias
    a = road.crear_via('A', 500, capacidad=5, vel_max_kmh=50)
    b = road.crear_via('B', 300, capacidad=3, vel_max_kmh=40)
    c = road.crear_via('C', 200, capacidad=4, vel_max_kmh=30)
    # interseccion y semaforos
    inter = road.crear_interseccion('X', coords=(0,0))
    s1 = Semaforo('S1', ciclo={'verde':3,'amarillo':1,'rojo':2})
    s2 = Semaforo('S2', ciclo={'verde':4,'amarillo':1,'rojo':3})
    inter.anexar_semaforo(s1)
    inter.anexar_semaforo(s2)
    # attach but also return roads
    return road, [a,b,c], [s1,s2]

def main():
    road, vias, semaforos = crear_escenario_simple()
    controller = TrafficController(road)
    # register semaphores in controller
    for s in semaforos:
        controller.registrar_semaforo(s)
    # sensors on via A and B
    sensor_a = FlowSensor(road.obtener_via('A'))
    sensor_b = FlowSensor(road.obtener_via('B'))
    sensor_a.agregar_observador(controller)
    sensor_b.agregar_observador(controller)
    sensor_a.start(); sensor_b.start()
    # create vehicles
    factory = VehiculoFactory()
    vehs = [
        factory.crear_vehiculo('Auto', ['A','B','C']),
        factory.crear_vehiculo('Bus', ['A','C']),
        factory.crear_vehiculo('Ambulancia', ['B','C']),
    ]
    for v in vehs:
        controller.add_vehicle(v)
    # mediator plan
    med = CorridorMediator(semaforos)
    med.green_wave(offset_seconds=1)
    # run simulation engine
    engine = SimulationEngine(controller)
    engine.run(duration_seconds=12)
    # stop sensors and semaphores
    sensor_a.stop(); sensor_b.stop()
    for s in semaforos:
        s.stop()
    if VERBOSE:
        print("[Main] Simulación completada. Resumen métricas:", engine.metrics.resumen())

if __name__ == '__main__':
    main()
