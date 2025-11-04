
# 🚦 PythonTrafficSim - Simulador de Tránsito Inteligente

## 📖 Descripción General
**PythonTrafficSim** es un simulador de tráfico urbano desarrollado en **Python 3.13**, diseñado para modelar el comportamiento del tránsito en una red de calles, semáforos y sensores.  
Permite observar cómo los **vehículos**, **semáforos** y **eventos dinámicos** (choques, bloqueos, redirecciones y fallas) interactúan en tiempo real.  
El sistema está completamente orientado a objetos e implementa múltiples **patrones de diseño** para garantizar escalabilidad y mantenimiento.

---
## 🎯 Objetivos del Proyecto
- Simular un entorno de **tránsito urbano inteligente**.
- Aplicar **patrones de diseño clásicos** (GoF) en un dominio práctico.
- Implementar un **motor de simulación extensible y modular**.
- Demostrar un enfoque educativo de ingeniería de software orientado a objetos.

---
## 🧩 Arquitectura del Sistema
El sistema está organizado en módulos independientes con responsabilidades bien definidas:

```
traffic_sim/
├── entidades/          # Vehículos, vías, semáforos e intersecciones
├── patrones/           # Implementaciones de patrones de diseño
│   ├── command/        # Bloqueos, desvíos y fallas
│   ├── factory/        # Creación de vehículos
│   ├── observer/       # Sensores y notificaciones
│   ├── state/          # Estados de semáforos
│   ├── strategy/       # Estrategias de conducción y rutas
│   └── mediator/       # Coordinación de semáforos
├── sensores/           # Sensores de flujo y ocupación
├── servicios/          # Red vial, simulación y métricas
├── control/            # Controlador central del tráfico
└── main.py             # Punto de entrada
```

---
## 🧠 Patrones de Diseño Implementados
| Patrón | Función |
|--------|----------|
| **Singleton** | Registro global de escenarios y métricas |
| **Factory Method** | Crea vehículos sin acoplar a clases concretas |
| **Observer** | Los sensores notifican al controlador eventos de tráfico |
| **Strategy** | Estrategias de conducción o rutas |
| **State** | Estados de los semáforos (Verde, Amarillo, Rojo, Intermitente) |
| **Mediator** | Coordina los semáforos de un corredor (Green Wave) |
| **Command** | Bloqueos, redirecciones y fallas reversibles |
| **Facade** | API simplificada para controlar el sistema |

---
## ⚙️ Ejecución del Simulador
### Requisitos
- Python 3.13+
- No requiere dependencias externas

### Ejecución
```bash
pip install -r requirements.txt
python main.py
```
El sistema mostrará los eventos en consola (modo *verbose*) indicando cambios de estado, bloqueos, choques y desvíos.

---
## 🚗 Escenario Simulado
**Vías:** A, B, C  
**Vehículos:** Auto, Bus, Camión, Ambulancia  
**Semáforos:** S1 y S2  
**Eventos dinámicos:** bloqueos, redirecciones, fallas temporales, comandos programados

Ejemplo de salida:
```
[Semáforo S1] Estado -> ROJO (dur=2s)
[Controller] Tick 3 - moviendo vehículos
[RoadBlockCommand] Ejecutando: bloqueando vía B
[RedirectCommand] Ejecutando: redirigiendo vehículos de B a C
[SemaforoFailureCommand] Ejecutando: Semáforo S1 falla
```

---
## 📊 Métricas
El módulo `MetricsService` registra eventos clave y genera resúmenes al finalizar la simulación.  
En versiones futuras incluirá almacenamiento persistente y visualización.

---
## 🔮 Extensiones Futuras
| Mejora | Descripción |
|--------|--------------|
| **Memento Pattern** | Guardar y restaurar estado del sistema |
| **Builder Pattern** | Construcción modular de escenarios |
| **Chain of Responsibility** | Manejo jerárquico de incidentes |
| **Visualización 2D/3D** | Renderizar la simulación gráficamente |

---
## 👨‍💻 Autor
**Luciano Farazum**  
Universidad de Mendoza – Ingeniería en Informática  
