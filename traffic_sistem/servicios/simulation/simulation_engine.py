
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
