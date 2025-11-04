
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
