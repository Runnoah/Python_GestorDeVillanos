import json
import clases 

lista_villanos = []

def menu():
    print("\n--- MENU DE LA AGENCIA ---")
    print("1. Agregar villano")
    print("2. Mostrar todos")
    print("3. Buscar por ID")
    print("4. Asignar plan")
    print("5. COMPLETAR PLAN (Nuevo)") 
    print("6. Eliminar villano")
    print("7. Guardar datos")
    print("8. Cargar datos")
    print("9. Salir")

def pedir_numero(texto):
    while True:
        valor = input(texto)
        if valor.isdigit(): 
            return int(valor)
        else:
            print("Error: Tienes que poner un número.")

def alta_villano():
    print("--- Nuevo Villano ---")
    nombre = input("Nombre: ")
    
    while True:
        id_villano = input("ID (3 letras min): ")
        if clases.Villano.es_id_valido(id_villano):
            break
        print("ID muy corto.")

    dinero = pedir_numero("Dinero inicial: ")
    
    es_mercenario = input("¿Es Mercenario? (si/no): ")
    if es_mercenario == "si":
        nivel = pedir_numero("Nivel (1-10): ")
        nuevo = clases.Mercenario(nombre, id_villano, dinero, nivel)
    else:
        nuevo = clases.Villano(nombre, id_villano, dinero)
    
    lista_villanos.append(nuevo)
    print("Guardado.")

def listar_villanos():
    print("--- Lista ---")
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
            for plan in encontrado.planes_malvados:
                print(f"- {plan.nombre} ({plan.estado}) - Coste: {plan.coste}")
    else:
        print("No existe ese ID.")

def asignar_plan_malvado():
    id_buscado = input("ID del villano: ")
    
    villano_encontrado = None
    for v in lista_villanos:
        if v.id_villano == id_buscado:
            villano_encontrado = v
            break 
            
    if villano_encontrado:
        print(f"Asignando plan a {villano_encontrado.nombre}")
        nom_plan = input("Nombre del plan: ")
        coste = pedir_numero("Coste: ")
        
        nuevo_plan = clases.PlanMalvado(nom_plan, coste)
        villano_encontrado.agregar_plan(nuevo_plan)
        print("Plan añadido.")
    else:
        print("Villano no encontrado.")

def completar_plan():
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
            print(f"- {p.nombre} (Estado: {p.estado}) Coste: {p.coste}")
            
        nombre_plan = input("¿Qué plan quieres marcar como completado?: ")
        
        villano_encontrado.realizar_accion_malvada(nombre_plan)
    else:
        print("Villano no encontrado.")

def eliminar_villano():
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
        print("Eliminado.")
    else:
        print("No se encontró.")

def guardar_datos():
    lista_para_guardar = []
    for v in lista_villanos:
        lista_para_guardar.append(v.to_dict())
        
    try:
        archivo = open("datos.json", "w")
        json.dump(lista_para_guardar, archivo, indent=4)
        archivo.close()
        print("Datos guardados manualmente.")
    except:
        print("Error al guardar.")

def cargar_datos():
    global lista_villanos
    
    if len(lista_villanos) > 0:
        print("\n¡ATENCIÓN! Tienes datos en memoria.")
        confirmacion = input("Si cargas del fichero, perderás los cambios no guardados. ¿Seguro? (si/no): ")
        if confirmacion.lower() != "si":
            print("Carga cancelada. No se han tocado tus datos.")
            return 

    try:
        archivo = open("datos.json", "r")
        datos = json.load(archivo)
        archivo.close()
        
        lista_villanos = [] 
        
        for d in datos:
            if d["tipo"] == "Mercenario":
                v = clases.Mercenario(d["nombre"], d["id"], d["dinero"], d["nivel"])
                v.set_salario(d["salario"])
            else:
                v = clases.Villano(d["nombre"], d["id"], d["dinero"])
                v.set_salario(d["salario"])
            
            for p_data in d["planes"]:
                plan = clases.PlanMalvado(p_data["nombre"], p_data["coste"], p_data["estado"])
                v.agregar_plan(plan)
            
            lista_villanos.append(v)
            
        print(f"Se han recuperado {len(lista_villanos)} villanos del archivo.")
    except:
        print("No se pudo cargar o el archivo no existe.")