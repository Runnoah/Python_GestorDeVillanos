# Python_GestorDeVillanos
# Proyecto Final Python: Gestor de Agencia de Villanos

Este proyecto consiste en una aplicación de consola para la gestión integral de una organización de villanos. Permite administrar personal (científicos y mercenarios), asignar planes malvados, gestionar presupuestos y persistir la información en bases de datos locales.

El proyecto ha sido desarrollado cumpliendo estrictamente con los requisitos de la asignatura, implementando Programación Orientada a Objetos (POO), manejo de ficheros, y estructuras de datos avanzadas.

##  Estructura del Proyecto 

El código está organizado modularmente en 3 archivos principales para facilitar el mantenimiento y la escalabilidad:

* **`main.py`**: Punto de entrada de la aplicación. Contiene el bucle principal y la estructura del menú.
* **`clases.py`**: Contiene la definición de clases, herencia y lógica de objetos.
* **`funciones.py`**: Contiene la lógica de negocio (CRUD), validaciones y gestión de entrada/salida.
* **`base_datos_villanos.json`**: Archivo generado automáticamente para la persistencia de datos.

##  Requisitos Técnicos Implementados

### 1. Programación Orientada a Objetos
El núcleo del proyecto se basa en una jerarquía de clases robusta ubicada en `clases.py`:
* **Clases (4 mínimo):** `Villano` (Padre), `CientificoLoco`, `Mercenario`, `PlanMalvado`.
* **Herencia:** `CientificoLoco` y `Mercenario` heredan de `Villano`.
* **Encapsulamiento:** Uso de atributos privados (`__salario`) protegidos con *getters* y *setters* para validar datos (no permitir salarios negativos).
* **Polimorfismo:** Sobrescritura del método `realizar_accion_malvada()` y uso de `super()` en los constructores.
* **Métodos especiales:**
    * `@staticmethod`: `validar_id()` para comprobar formatos sin instanciar.
    * `@classmethod`: `desde_texto()` como constructor alternativo.

### 2. Tipos de Datos Avanzados 
* **Listas de Objetos:** La "base de datos" en memoria es una lista que almacena instancias de `Villano`.
* **Diccionarios:** Se utilizan para la indexación rápida en búsquedas (Búsqueda por ID).
* **Estructuras Anidadas:** Cada objeto `Villano` contiene una lista interna de objetos `PlanMalvado`.

### 3. Entrada y Salida de Información 
* **Persistencia:** Lectura y escritura de datos en formato JSON (`json`).
* **Validación:** Uso de `input()` validado dentro de bucles `while` para asegurar datos correctos (ej: tipos de datos numéricos).
* **Formato:** Salida por consola formateada y limpia.

### 4. Estructuras de Control
* **Menú Interactivo:** Controlado por un bucle `while` principal.
* **Manejo de Errores:** Bloques `try-except` para capturar errores de entrada y evitar el cierre inesperado del programa.
* **Condicionales:** Uso extensivo de `if/elif/else` para la lógica de navegación.

##  Funcionalidades (Manual de Uso)

1.  **Reclutar Villano:** Permite dar de alta Científicos o Mercenarios, validando su ID y salario.
2.  **Listar Plantilla:** Muestra todos los empleados y sus características específicas.
3.  **Buscar Villano:** Localiza a un empleado por su ID único.
4.  **Asignar Plan (Modificación):** Añade un plan malvado a un villano existente (modifica la estructura interna del objeto).
5.  **Despedir Villano:** Elimina un objeto de la lista.
6.  **Guardar Datos:** Exporta el estado actual a `base_datos_villanos.json`.
7.  **Cargar Datos:** Importa el estado anterior desde el fichero JSON.

## Ejecución

Para ejecutar el programa, asegúrate de tener Python instalado y corre el siguiente comando en la terminal:

## Autores

[Estefania Castellanos Rodriguez]
[Rubén García Cubero]

```bash
python main.py