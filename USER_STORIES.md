
# 🧩 Historias de Usuario - PythonTrafficSim

## 🏙️ Épica 1: Configuración del Entorno Urbano
**Como** desarrollador, **quiero** definir vías e intersecciones, **para** simular distintos escenarios.

**Criterios de Aceptación:**
- Crear vías con capacidad, longitud y velocidad máxima.
- Asociar semáforos a intersecciones.
- Permitir conexiones entre vías.

**Módulos:** `road_network_service.py`, `via.py`, `interseccion.py`  
**Patrones:** *Singleton*, *Factory*

---
## 🚗 Épica 2: Gestión de Vehículos
**Como** operador, **quiero** crear distintos tipos de vehículos, **para** evaluar su comportamiento.

**Criterios:**
- Generar vehículos con rutas predefinidas.
- Seguir estrategias de conducción (conservadora/agresiva).
- Avanzar automáticamente cada tick.

**Módulos:** `vehiculo_factory.py`, `vehiculo.py`  
**Patrones:** *Factory*, *Strategy*

---
## 🚦 Épica 3: Control Semafórico Inteligente
**Como** sistema de control, **quiero** gestionar semáforos, **para** coordinar el tránsito.

**Criterios:**
- Cambiar entre verde, amarillo, rojo e intermitente.
- Permitir sincronización entre semáforos (Green Wave).

**Módulos:** `semaforo.py`, `semaforo_state.py`, `corridor_mediator.py`  
**Patrones:** *State*, *Mediator*

---
## 🧭 Épica 4: Manejo de Incidentes y Eventos Dinámicos
**Como** controlador central, **quiero** manejar eventos como choques o bloqueos, **para** simular situaciones reales.

**Criterios:**
- Bloquear vías mediante comandos reversibles.
- Redirigir vehículos automáticamente.
- Falla de semáforos controlada (modo intermitente).
- Programar comandos futuros.

**Módulos:** `road_block_command.py`, `redirect_command.py`, `semaforo_failure_command.py`, `scheduled_command.py`  
**Patrones:** *Command*, *Observer*

---
## 📈 Épica 5: Métricas y Monitoreo
**Como** analista, **quiero** registrar métricas, **para** analizar el desempeño del sistema.

**Criterios:**
- Registrar eventos de tráfico y cambios de estado.
- Generar resumen al finalizar la simulación.

**Módulos:** `metrics_service.py`, `simulation_engine.py`  
**Patrones:** *Observer*, *Singleton*

---
## 🧠 Épica 6: Historias Técnicas
| ID | Descripción | Patrón | Módulo |
|----|--------------|--------|--------|
| HT-01 | Aplicar Factory para creación de vehículos | Factory | `vehiculo_factory.py` |
| HT-02 | Implementar Observer para sensores | Observer | `flow_sensor.py`, `occupancy_sensor.py` |
| HT-03 | Controlar estados del semáforo | State | `semaforo_state.py` |
| HT-04 | Comandos reversibles (bloqueos, fallas) | Command | `command/` |
| HT-05 | Coordinar semáforos | Mediator | `corridor_mediator.py` |
| HT-06 | Interfaz simplificada para control | Facade | `traffic_control_facade.py` |

---
## 🔮 Historias Futuras
- **HF-01:** Añadir *Memento* para rollback.
- **HF-02:** Implementar *Builder* para escenarios.
- **HF-03:** Incorporar *Chain of Responsibility*.
- **HF-04:** Visualización 2D/3D.
- **HF-05:** Conexión remota mediante *Proxy Pattern*.

---
**Autor:** Luciano Farazum  
Universidad de Mendoza – Ingeniería en Informática
