
class CorridorMediator:
    def __init__(self, semaforos):
        self.semaforos = semaforos

    def green_wave(self, offset_seconds=2):
        # very simple: stagger start times by offset
        for idx, s in enumerate(self.semaforos):
            # not enforcing timing, just print plan
            print(f"[Mediator] Planificando GreenWave: Semáforo {s.id} offset {idx * offset_seconds}s")
