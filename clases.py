import json

# Clase Plan Malvado
class PlanMalvado:
    def __init__(self, nombre, coste, estado="En proceso"):
        self.nombre = nombre
        self.coste = coste
        self.estado = estado
    
    def __str__(self):
        return f"Plan: {self.nombre} | Coste: {self.coste} | Estado: {self.estado}"

# Clase Villano
class Villano:

    cantidad_villanos = 0 
    
    def __init__(self, nombre, id_villano, dinero, salario=1000):
        self.nombre = nombre
        self.id_villano = id_villano
        self.dinero = dinero
        self.salario = salario         
        self.planes_malvados = [] 
        Villano.cantidad_villanos = Villano.cantidad_villanos + 1
      
    def get_salario(self):
        return self.salario
    
    def set_salario(self, nuevo_salario):
        if nuevo_salario > 0:
            self.salario = nuevo_salario
        else:
            print("Error: El salario no puede ser negativo.")
    
    def agregar_plan(self, plan): 
        self.planes_malvados.append(plan)
        
    def realizar_accion_malvada(self, nombre_plan):

        encontrado = False

        for plan in self.planes_malvados:
            if plan.nombre == nombre_plan:
                encontrado = True
                if self.dinero >= plan.coste:
                    plan.estado = "Completado"
                    self.dinero = self.dinero - plan.coste
                    print(f"¡Plan {plan.nombre} completado!")
                else:
                    print("No tienes suficiente dinero.")
                break 
        
        if encontrado == False:
            print("El plan no existe.")

    @classmethod
    def total_villanos(cls):
        print(f"Total de villanos creados: {cls.cantidad_villanos}")

    @staticmethod
    def es_id_valido(id_villano):
        if len(id_villano) >= 3:
            return True
        else:
            return False

    def to_dict(self):
        lista_planes_datos = []
        for p in self.planes_malvados:
            datos_plan = {"nombre": p.nombre, "coste": p.coste, "estado": p.estado}
            lista_planes_datos.append(datos_plan)

        return {
            "tipo": "Villano",
            "nombre": self.nombre,
            "id": self.id_villano,
            "dinero": self.dinero,
            "salario": self.salario, 
            "planes": lista_planes_datos
        }
    
    def realizar_accion_malvada(self, nombre_plan):
        encontrado = False
        for plan in self.planes_malvados:
            if plan.nombre == nombre_plan:
                encontrado = True
                if self.dinero >= plan.coste:
                    plan.estado = "Completado"
                    self.dinero = self.dinero - plan.coste
                    print(f"¡Éxito! Plan {plan.nombre} completado.")
                    print(f"Dinero restante: {self.dinero}")
                else:
                    print(f"Error: El plan cuesta {plan.coste} y solo tienes {self.dinero}.")
                break 
        
        if encontrado == False:
            print("El plan no existe o te has equivocado de nombre.")
    
    def __str__(self):
        return f"Villano: {self.nombre} (ID: {self.id_villano}) - Dinero: {self.dinero}"

class Mercenario(Villano):

    def __init__(self, nombre, id_villano, dinero, nivel):
        super().__init__(nombre, id_villano, dinero)
        self.nivel = nivel

    def realizar_accion_malvada(self, nombre_plan):
        print("MERCENARIO CONTRATADO")
        super().realizar_accion_malvada(nombre_plan)
        self.dinero = self.dinero + 100 

    def to_dict(self):
        datos = super().to_dict()
        datos["tipo"] = "Mercenario"
        datos["nivel"] = self.nivel
        return datos