# Documentación del Proyecto: Gestor de Villanos

## 2. Descripción del proyecto
El proyecto "Gestor de Villanos" es una aplicación de consola en Python diseñada para administrar una agencia de villanos. Permite gestionar una base de datos de villanos con diferentes perfiles (Clásico, Mercenario, Científico Loco, Brujo), crear y asignar planes malvados, y llevar un control de los recursos financieros y el estado de las operaciones. El sistema incluye persistencia de datos mediante archivos JSON, permitiendo guardar y cargar el estado de la agencia entre sesiones.

## 3. Funcionalidades principales
El sistema ofrece las siguientes funcionalidades clave:

1.  **Gestión de Villanos**:
    *   **Alta de Villanos**: Creación de nuevos villanos con generación automática de ID. Soporta diferentes tipos de villanos con atributos únicos (Arma, Tecnología, Poder).
    *   **Listado**: Visualización completa de todos los villanos registrados y sus estados.
    *   **Búsqueda**: Localización rápida de villanos por su ID único.
    *   **Eliminación**: Borrado de villanos de la base de datos.
2.  **Gestión de Planes Malvados**:
    *   **Creación de Planes**: Definición de nuevos planes con nombre y recompensa monetaria.
    *   **Asignación**: Vinculación de planes disponibles a villanos específicos.
    *   **Completar Planes**: Ejecución de planes, actualizando el estado a "Completado" y sumando la recompensa al dinero del villano.
3.  **Persistencia**:
    *   **Guardado/Carga**: Los datos se almacenan en `datos.json`, permitiendo recuperar la información en futuras ejecuciones.
4.  **Sistema de Tipos**:
    *   Implementa una jerarquía de clases donde cada tipo de villano tiene comportamientos especializados al realizar acciones malvadas.

## 4. Diagrama de clases

```mermaid
classDiagram
    class PlanMalvado {
        +String nombre
        +float recompensa
        +String estado
        +__str__()
    }

    class Villano {
        +String nombre
        +String id_villano
        +float dinero
        +int nivel
        +float salario
        +List~PlanMalvado~ planes_malvados
        +get_salario()
        +set_salario(nuevo_salario)
        +agregar_plan(plan)
        +realizar_accion_malvada(nombre_plan)
        +to_dict()
        +__str__()
    }

    class Mercenario {
        +String arma
        +realizar_accion_malvada(nombre_plan)
        +to_dict()
    }

    class CientificoLoco {
        +String tecnologia
        +realizar_accion_malvada(nombre_plan)
        +to_dict()
    }

    class Brujo {
        +String poder
        +realizar_accion_malvada(nombre_plan)
        +to_dict()
    }

    Villano <|-- Mercenario
    Villano <|-- CientificoLoco
    Villano <|-- Brujo
    Villano o-- PlanMalvado : tiene
```

## 5. Explicación de la herencia utilizada
El proyecto utiliza herencia para especializar el comportamiento de los distintos tipos de villanos, manteniendo una base común de código.

*   **Clase Base (`Villano`)**: Contiene los atributos y métodos comunes a todos los villanos (nombre, ID, dinero, gestión de planes). Implementa la lógica base de `realizar_accion_malvada` que marca el plan como completado y cobra la recompensa.
*   **Subclases (`Mercenario`, `CientificoLoco`, `Brujo`)**: Heredan de `Villano` y extienden su funcionalidad:
    *   **Atributos específicos**: Cada subclase añade un atributo único (`arma` para Mercenario, `tecnologia` para Científico Loco, `poder` para Brujo).
    *   **Polimorfismo en `realizar_accion_malvada`**: Cada subclase sobrescribe este método para añadir una "forma de actuar" propia (imprimiendo mensajes específicos como "ATACANDO CON..." o "Convocando poder...") antes de llamar al método de la clase padre (`super().realizar_accion_malvada`) para finalizar la lógica común.
    *   **Serialización (`to_dict`)**: Sobrescriben el método de conversión a diccionario para incluir el campo "tipo" y sus atributos específicos al guardar en JSON, permitiendo reconstruir el objeto correcto.

## 6. Estructura de archivos
La estructura del proyecto es la siguiente:

```text
Python_GestorDeVillanos/
├── .git/               # Control de versiones
├── __pycache__/        # Archivos compilados de Python
├── clases.py           # Definición de clases (Modelo)
├── datos.json          # Base de datos (Persistencia)
├── funciones.py        # Lógica de negocio y menús (Controlador)
├── main.py             # Punto de entrada (Vista/Ejecución)
└── README.md           # Documentación general
```

## 7. Capturas del programa en funcionamiento

### Menú Principal
Al iniciar la aplicación, se presenta el menú de gestión:
```text
Iniciando sistema...
=======================================
       MENU DE LA AGENCIA MALVADA      
=======================================
 1. Agregar villano
 2. Mostrar todos
 3. Buscar por ID
 4. Crear plan
 5. Asignar plan
 6. Completar plan
 7. Eliminar villano
 8. Guardar datos
 9. Guardar y Salir
=======================================
=======================================

Elige opción: 
```

### Alta de Villano (Ejemplo)
Interacción típica para crear un nuevo villano:
```text
Elige opción: 1
--- Nuevo Villano ---
Nombre: Dr. Doom
ID asignado automáticamente: 001
Dinero inicial: 5000
Nivel (1-10): 5
Tipo de Villano:
1. Villano Clásico
2. Mercenario
3. Científico Loco
4. Brujo
Elige tipo (1-4): 3
Tecnología especial: Rayo Laser
Guardado.
```

### Ejecutar Acción Malvada (Polimorfismo)
Cuando un **Científico Loco** completa un plan, se muestra su comportamiento específico:
```text
Elige opción: 6
ID del villano que completó el plan: 001
Planes de Dr. Doom:
- Conquistar el Mundo (Estado: En proceso) Recompensa: 1000000
¿Qué plan quieres marcar como completado?: Conquistar el Mundo

Usando tecnología Rayo Laser...
¡Éxito! Plan Conquistar el Mundo completado.
Dinero total: 1005000
```
