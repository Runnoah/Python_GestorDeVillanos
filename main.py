import funciones

def main():
    print("Iniciando sistema...")
    
    while True:
        funciones.menu()
        
        opcion = input("\nElige opción: ")
        
        try:
            if opcion == "1":
                funciones.alta_villano()
            elif opcion == "2":
                funciones.listar_villanos() 
            elif opcion == "3":
                funciones.buscar_villano_por_id()
            elif opcion == "4":
                funciones.asignar_plan_malvado()
            elif opcion == "5":
                funciones.completar_plan()
            elif opcion == "6":
                funciones.eliminar_villano()
            elif opcion == "7":
                funciones.guardar_datos()
            elif opcion == "8":
                funciones.cargar_datos()
            elif opcion == "9":
                print("Cerrando sistema. ¡Adiós!")
                break
            else:
                print("Opción incorrecta.")
                
        except Exception as error:
            print(f"Ocurrió un error inesperado: {error}")

if __name__ == "__main__":
    main()