"""
Archivo integrador generado automaticamente
Directorio: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/command
Fecha: 2025-11-04 17:17:48
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: command.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/command/command.py
# ================================================================================


class Command:
    def execute(self): raise NotImplementedError
    def undo(self): raise NotImplementedError


# ================================================================================
# ARCHIVO 2/2: emergency_preempt_command.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/command/emergency_preempt_command.py
# ================================================================================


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


