"""
Archivo integrador generado automaticamente
Directorio: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/facade
Fecha: 2025-11-04 17:17:48
Total de archivos integrados: 1
"""

# ================================================================================
# ARCHIVO 1/1: traffic_control_facade.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/patrones/facade/traffic_control_facade.py
# ================================================================================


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


