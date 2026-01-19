import funciones

def main():
    
    while True:
        funciones.menu()
        
        try:
            opcion = input("\nSelecciona una opción: ")
            
            if opcion == "1":
                funciones.alta_villano()
            elif opcion == "2":
                funciones.listar_villanos() 
            elif opcion == "3":
                funciones.buscar_villano_por_id()
            elif opcion == "4":
                funciones.asignar_plan_malvado()
            elif opcion == "5":
                funciones.eliminar_villano()
            elif opcion == "6":
                funciones.guardar_datos()
            elif opcion == "7":
                funciones.cargar_datos()
            elif opcion == "8":
                print("Cerrando sistema de la agencia...")
                break
            else:
                print("Opción no válida. Inténtalo de nuevo.")
                
        except Exception as e:
            print(f"Ha ocurrido un error inesperado: {e}")