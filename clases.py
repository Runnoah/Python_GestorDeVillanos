import json

#Clase Soporte (se usa en Villano)
class PlanMalvado:
    def __init__(self, nombre, coste, estado="En proceso"):
        self.nombre = nombre
        self.coste = coste
        self.estado = estado
    
    def __str__(self):
        return f"Plan: {self.nombre} | Coste: {self.coste} | Estado: {self.estado}"
      
#Clase Padre  
class Villano:
    #hay una tasa de impuestos para todos los villanos 
    tasa_impuestos_maldad = 0.15
    
    def __init__(self, nombre, id_villano, dinero):
        self.nombre = nombre
        self.id_villano = id_villano
        self.dinero = dinero
        self.planes_malvados = [] 
      
      
    @property
    def salario(self):
        return self.__salario
    
    @salario.setter
    def salario(self, nuevo_salario):
        if nuevo_salario > 0:
            self.__salario = nuevo_salario
        else:
            print("Error: El salario no puede ser negativo.")
    
def agregar_plan(self,plan): 
    """Agrega un objeto PlanMalvado a la lista del villano."""
    self.lista_planes.append(plan)
    
def realizar_accion_malvada(self, plan):
    """Marca un plan malvado como 'Completado' y deduce su coste del dinero del villano."""
    if plan in self.planes_malvados:
        plan.estado = "Completado"
        self.dinero -= plan.coste
    else:
        print("El plan no existe en la lista de planes malvados.")
    
class Mercenario(Villano):

    def __init__(self, nombre, id_villano, dinero, nivel):
        super().__init__(nombre, id_villano, dinero)
        self.nivel = nivel
        
    