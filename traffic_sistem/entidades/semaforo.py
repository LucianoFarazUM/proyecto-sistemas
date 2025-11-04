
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
