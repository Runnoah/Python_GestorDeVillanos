# Python_GestorDeVillanos
# Proyecto Final Python: Gestor de Agencia de Villanos

Este proyecto consiste en una aplicación de consola para la gestión integral de una organización de villanos. Permite administrar personal (científicos, brujos y mercenarios), gestionar una reserva global de planes malvados, asignar misiones y persistir toda la información en un sistema de archivos JSON.

##  Lógica del Sistema

### Estructura de Datos y Clases
El sistema se basa en una jerarquía de clases polimórfica (`clases.py`):
*   **`Villano` (Base)**: Define los atributos comunes como `nombre`, `id`, `dinero` (saldo acumulado) y `nivel`.
*   **`Mercenario`**: Hereda de Villano. Añade el atributo `arma` para definir su equipo de combate.
*   **`CientificoLoco`**: Hereda de Villano. Añade el atributo `tecnologia` para sus inventos.
*   **`Brujo`**: Hereda de Villano. Añade el atributo `poder` para definir su magia característica.
*   **`PlanMalvado`**: Define una misión con un `nombre`, una `recompensa` (dinero que se gana al completarlo) y un `estado`.

### Flujo de Trabajo (Menú)
El sistema opera mediante un menú interactivo en `main.py` que orquesta las funciones definidas en `funciones.py`:
1.  **Alta de Villanos**:
    *   Generación automática de IDs (incremental "001", "002"...).
    *   Validación de nombres duplicados.
    *   Selección de tipo de villano y atributos específicos (Nivel, Arma, Poder, Tecnología).
2.  **Gestión de Planes (Desacoplada)**:
    *   **Crear Plan**: Se generan planes y se almacenan en una **reserva global** (`lista_planes_disponibles`). No se asignan inmediatamente.
    *   **Asignar Plan**: Se selecciona un villano y se le asigna un plan retirado de la reserva global.
    *   **Completar Plan**: El villano completa la misión y el valor de la `recompensa` se suma a su saldo de `dinero`.
3.  **Persistencia (JSON)**:
    *   El sistema carga automáticamente los datos de `datos.json` al iniciar.
    *   Guarda la información en dos estructuras separadas:
        *   `"villanos"`: Lista de todos los villanos y su historial de planes asignados/completados.
        *   `"planes_disponibles"`: Lista de planes creados pero aún no asignados.
        *   `"planes_totales"`: (Solo reporte) Un historial agregado de todos los planes de todos los villanos.

##  Memoria de Cambios Realizados

A continuación se detalla el historial de refactorizaciones y mejoras implementadas en la última iteración:

### 1. Refactorización del Menú y Flujo
*   **Auto-Carga**: Se eliminó la opción manual de "Cargar Datos". El sistema ahora carga `datos.json` silenciosamente al iniciar.
*   **Guardado y Salida**: Se eliminó la opción "0. Salir" y "9. Cargar". La única forma segura de salir es la opción "9. Guardar y Salir", garantizando la persistencia.
*   **Desacople de Planes**: Se separó la creación de la asignación. Antes se creaba y asignaba en el mismo paso. Ahora existe un "pool" de planes disponibles.

### 2. Ampliación del Modelo de Datos (POO)
*   **Nuevas Clases**: Se añadieron `CientificoLoco` y `Brujo` al sistema.
*   **Atributos Específicos**:
    *   `Mercenario`: Ahora tiene `arma`.
    *   `Brujo`: Ahora tiene `poder`.
    *   `CientificoLoco`: Tiene `tecnologia`.
*   **Estandarización**: Se promovió el atributo `nivel` a la clase base `Villano`, por lo que todos los tipos de villanos ahora tienen nivel.

### 3. Refactorización Económica
*   **Coste -> Recompensa**: Se invirtió la lógica económica. Los planes ya no tienen un "coste" que resta dinero, sino una "recompensa" que **suma** dinero al villano al completarse.
*   **Validación de Datos**:
    *   Se implementó control de duplicados para evitar Nombres o IDs repetidos.
    *   Se automatizó la generación de IDs, eliminando la entrada manual propensa a errores.

### 4. Estructura de Archivos
*   **Limpieza**: Se eliminó la carpeta `__pycache__` y se aseguraron rutas relativas limpias.
*   **JSON Estructurado**: Se modificó `datos.json` para soportar la nueva arquitectura con secciones diferenciadas para villanos y planes disponibles.

## Ejecución
Para iniciar el sistema:
```bash
python main.py
```

## Autores
[Estefania Castellanos Rodriguez]
[Rubén García Cubero]