# --- IMPORTACIONES ---
import json
import clases 

# --- VARIABLES GLOBALES ---
lista_villanos = []
lista_planes_disponibles = []
cambios_sin_guardar = False

# --- FUNCIONES DE MENU Y UTILIDADES ---
def menu():
    print("\n=======================================")
    print("       MENU DE LA AGENCIA MALVADA      ")
    print("=======================================")
    print(" 1. Agregar villano")
    print(" 2. Mostrar todos")
    print(" 3. Buscar por ID")
    print(" 4. Crear plan")
    print(" 5. Asignar plan")
    print(" 6. Completar plan") 
    print(" 7. Eliminar villano")
    print(" 8. Guardar datos")
    print(" 9. Guardar y Salir")
    print("=======================================")
    print("=======================================")

def pedir_numero(texto):
    while True:
        valor = input(texto)
        if valor.isdigit(): 
            return int(valor)
        else:
            print("Error: Tienes que poner un número.")

# --- GESTIÓN DE VILLANOS (ALTA, BAJA, CONSULTA) ---
def alta_villano():
    global cambios_sin_guardar
    print("--- Nuevo Villano ---")
    while True:
        nombre = input("Nombre: ")
        existe_nombre = False
        for v in lista_villanos:
            if v.nombre.lower() == nombre.lower():
                existe_nombre = True
                break
        
        if existe_nombre:
            print("Error: Ya existe un villano con ese nombre.")
        else:
            break
    
    # Generación automática de ID
    max_id = 0
    for v in lista_villanos:
        if v.id_villano.isdigit():
            val = int(v.id_villano)
            if val > max_id:
                max_id = val
    
    nuevo_id_num = max_id + 1
    id_villano = f"{nuevo_id_num:03d}"
    print(f"ID asignado automáticamente: {id_villano}")

    dinero = pedir_numero("Dinero inicial: ")
    nivel = pedir_numero("Nivel (1-10): ")
    
    print("Tipo de Villano:")
    print("1. Villano Clásico")
    print("2. Mercenario")
    print("3. Científico Loco")
    print("4. Brujo")
    tipo = input("Elige tipo (1-4): ")

    if tipo == "2":
        arma = input("Arma principal: ")
        nuevo = clases.Mercenario(nombre, id_villano, dinero, nivel, arma)
    elif tipo == "3":
        tecnologia = input("Tecnología especial: ")
        nuevo = clases.CientificoLoco(nombre, id_villano, dinero, nivel, tecnologia)
    elif tipo == "4":
        poder = input("Poder mágico característico: ")
        nuevo = clases.Brujo(nombre, id_villano, dinero, nivel, poder)
    else:
        nuevo = clases.Villano(nombre, id_villano, dinero, nivel)
    
    lista_villanos.append(nuevo)
    cambios_sin_guardar = True
    print("Guardado.")

def listar_villanos():
    print("--- Lista ---")
    if not lista_villanos:
        print("NO HAY DATOS")
    else:
        for v in lista_villanos:
            print(v) 

def buscar_villano_por_id():
    buscado = input("Dime el ID: ")
    encontrado = None
    for v in lista_villanos:
        if v.id_villano == buscado:
            encontrado = v
            break
            
    if encontrado:
        print("¡Encontrado!")
        print(encontrado)
        if len(encontrado.planes_malvados) > 0:
            print("Sus planes:")
            print("Sus planes:")
            for plan in encontrado.planes_malvados:
                print(f"- {plan.nombre} ({plan.estado}) - Recompensa: {plan.recompensa}")
    else:
        print("No existe ese ID.")

# --- GESTIÓN DE PLANES ---
def crear_plan():
    global cambios_sin_guardar
    print("--- Nuevo Plan Malvado ---")
    nombre = input("Nombre del plan: ")
    recompensa = pedir_numero("Recompensa: ")
    nuevo_plan = clases.PlanMalvado(nombre, recompensa)
    lista_planes_disponibles.append(nuevo_plan)
    cambios_sin_guardar = True
    print("Plan creado y almacenado en la reserva.")

def asignar_plan_malvado():
    global cambios_sin_guardar
    
    if not lista_planes_disponibles:
        print("No hay planes disponibles. Crea uno primero (Opción 4).")
        return

    id_buscado = input("ID del villano: ")
    
    villano_encontrado = None
    for v in lista_villanos:
        if v.id_villano == id_buscado:
            villano_encontrado = v
            break 
            
    if villano_encontrado:
        print(f"Asignando plan a {villano_encontrado.nombre}")
        print("Planes disponibles:")
        for i, plan in enumerate(lista_planes_disponibles):
            print(f"{i + 1}. {plan.nombre} (Recompensa: {plan.recompensa})")
            
        seleccion = pedir_numero("Elige el número del plan: ")
        if 1 <= seleccion <= len(lista_planes_disponibles):
            plan_elegido = lista_planes_disponibles.pop(seleccion - 1)
            villano_encontrado.agregar_plan(plan_elegido)
            cambios_sin_guardar = True
            print("Plan asignado correctamente.")
        else:
            print("Selección inválida.")
    else:
        print("Villano no encontrado.")

def completar_plan():
    global cambios_sin_guardar
    id_buscado = input("ID del villano que completó el plan: ")
    
    villano_encontrado = None
    for v in lista_villanos:
        if v.id_villano == id_buscado:
            villano_encontrado = v
            break
    
    if villano_encontrado:
        print(f"Planes de {villano_encontrado.nombre}:")
        if not villano_encontrado.planes_malvados:
            print("No tiene planes asignados.")
            return

        for p in villano_encontrado.planes_malvados:
            print(f"- {p.nombre} (Estado: {p.estado}) Recompensa: {p.recompensa}")
            
        nombre_plan = input("¿Qué plan quieres marcar como completado?: ")
        
        villano_encontrado.realizar_accion_malvada(nombre_plan)
        cambios_sin_guardar = True
    else:
        print("Villano no encontrado.")

def eliminar_villano():
    global cambios_sin_guardar
    id_buscado = input("ID a borrar: ")
    
    posicion = -1
    contador = 0
    for v in lista_villanos:
        if v.id_villano == id_buscado:
            posicion = contador
            break
        contador = contador + 1
        
    if posicion != -1:
        lista_villanos.pop(posicion)
        cambios_sin_guardar = True
        print("Eliminado.")
    else:
        print("No se encontró.")

# --- PERSISTENCIA DE DATOS (JSON) ---
def guardar_datos():
    global cambios_sin_guardar
    lista_planes_totales = [] # Lista de historial de planes asignados a villanos
    lista_planes_pool = []    # Lista de planes disponibles (sin asignar)
    lista_villanos_data = []

    # 1. Guardar Villanos
    for v in lista_villanos:
        v_data = v.to_dict()
        lista_villanos_data.append(v_data)
        
        # Recolectamos planes ASIGNADOS para la lista separada (historial)
        for p in v.planes_malvados:
            plan_data = {
                "villano_id": v.id_villano,
                "villano_nombre": v.nombre,
                "nombre_plan": p.nombre,
                "recompensa": p.recompensa,
                "estado": p.estado
            }
            lista_planes_totales.append(plan_data)
            
    # 2. Guardar Planes Disponibles
    for p in lista_planes_disponibles:
        p_data = {
            "nombre": p.nombre,
            "recompensa": p.recompensa,
            "estado": p.estado
        }
        lista_planes_pool.append(p_data)
        
    datos_finales = {
        "villanos": lista_villanos_data,
        "planes_totales": lista_planes_totales,
        "planes_disponibles": lista_planes_pool
    }

    try:
        archivo = open("datos.json", "w")
        json.dump(datos_finales, archivo, indent=4)
        archivo.close()
        print("Datos guardados manualmente.")
        cambios_sin_guardar = False
    except:
        print("Error al guardar.")

def cargar_datos(silencioso=False):
    global lista_villanos
    global lista_planes_disponibles
    global cambios_sin_guardar
    
    if not silencioso and len(lista_villanos) > 0:
        print("\n¡ATENCIÓN! Tienes datos en memoria.")
        confirmacion = input("Si cargas del fichero, perderás los cambios no guardados. ¿Seguro? (si/no): ")
        if confirmacion.lower() != "si":
            print("Carga cancelada. No se han tocado tus datos.")
            return 

    try:
        archivo = open("datos.json", "r")
        datos_leidos = json.load(archivo)
        archivo.close()
        
        lista_villanos = [] 
        
        if isinstance(datos_leidos, dict):
            datos_villanos = datos_leidos.get("villanos", [])
            datos_pool = datos_leidos.get("planes_disponibles", [])
        else:
            datos_villanos = datos_leidos # Formato antiguo
            datos_pool = []
            
        lista_planes_disponibles = []
        for p_data in datos_pool:
            recompensa = p_data.get("recompensa", p_data.get("ganancia", p_data.get("coste", 0)))
            plan = clases.PlanMalvado(p_data["nombre"], recompensa, p_data["estado"])
            lista_planes_disponibles.append(plan)
            # Leemos el nivel, por defecto 1 si no existe (retrocompatibilidad)
            nivel = d.get("nivel", 1)

            if d["tipo"] == "Mercenario":
                # Recuperar arma si existe, sino un default
                arma = d.get("arma", "Desconocida")
                v = clases.Mercenario(d["nombre"], d["id"], d["dinero"], nivel, arma)
                v.set_salario(d["salario"])
            elif d["tipo"] == "CientificoLoco":
                v = clases.CientificoLoco(d["nombre"], d["id"], d["dinero"], nivel, d["tecnologia"])
                v.set_salario(d["salario"])
            elif d["tipo"] == "Brujo":
                # Recuperar poder si existe 'poder' o legacy 'poder_magico'
                poder = d.get("poder", d.get("poder_magico", "Energía Mística"))
                v = clases.Brujo(d["nombre"], d["id"], d["dinero"], nivel, poder)
                v.set_salario(d["salario"])
            else:
                v = clases.Villano(d["nombre"], d["id"], d["dinero"], nivel)
                v.set_salario(d["salario"])
            
            for p_data in d["planes"]:
                recompensa = p_data.get("recompensa", p_data.get("ganancia", p_data.get("coste", 0)))
                plan = clases.PlanMalvado(p_data["nombre"], recompensa, p_data["estado"])
                v.agregar_plan(plan)
            
            lista_villanos.append(v)
            
        if not silencioso:
            print(f"Se han recuperado {len(lista_villanos)} villanos del archivo.")
        cambios_sin_guardar = False
    except:
        if not silencioso:
            print("No se pudo cargar o el archivo no existe.")