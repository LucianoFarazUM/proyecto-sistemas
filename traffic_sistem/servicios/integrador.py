"""
Archivo integrador generado automaticamente
Directorio: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/servicios
Fecha: 2025-11-04 17:17:48
Total de archivos integrados: 1
"""

# ================================================================================
# ARCHIVO 1/1: metrics_service.py
# Ruta: /home/luciano/Descargas/PythonTrafficSim/traffic_sistem/servicios/metrics_service.py
# ================================================================================


class MetricsService:
    def __init__(self):
        self.events = []

    def registrar(self, evento):
        self.events.append(evento)

    def resumen(self):
        total = len(self.events)
        return {'events': total, 'last': self.events[-1] if self.events else None}


