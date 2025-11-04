"""
Archivo integrador generado automaticamente
Directorio: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/mediator
Fecha: 2025-11-04 17:17:48
Total de archivos integrados: 1
"""

# ================================================================================
# ARCHIVO 1/1: corridor_mediator.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/mediator/corridor_mediator.py
# ================================================================================


class CorridorMediator:
    def __init__(self, semaforos):
        self.semaforos = semaforos

    def green_wave(self, offset_seconds=2):
        # very simple: stagger start times by offset
        for idx, s in enumerate(self.semaforos):
            # not enforcing timing, just print plan
            print(f"[Mediator] Planificando GreenWave: Semáforo {s.id} offset {idx * offset_seconds}s")


