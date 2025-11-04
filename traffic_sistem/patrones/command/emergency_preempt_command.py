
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
