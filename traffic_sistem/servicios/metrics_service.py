
class MetricsService:
    def __init__(self):
        self.events = []

    def registrar(self, evento):
        self.events.append(evento)

    def resumen(self):
        total = len(self.events)
        return {'events': total, 'last': self.events[-1] if self.events else None}
