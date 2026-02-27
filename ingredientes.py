class Ingredientes:

    def __init__(self, nombre, salud):
        self.nombre_ingrediente = nombre
        self.salud_alimento = salud

    def ver_detalles(self):
        return f"Nombre: {self.nombre_ingrediente}, Salud: {self.salud_alimento}"

    def get_salud(self):
        return self.salud_alimento

    def set_salud(self, nueva_salud):
        self.salud_alimento = nueva_salud

    def cortar_final(self):
        print(f"{self.nombre_ingrediente} ha sido completamente cortado.")

#clase hija 1 cebolla
class Cebolla(Ingredientes):
    
    def __init__(self, nombre, salud, condicion):
        super().__init__(nombre, salud)
        self.condicion_ingrediente = condicion

    def cambiar_condicion(self, nueva_condicion):
        self.condicion_ingrediente = nueva_condicion

    def mostrar_detalles(self):
        return f"{self.ver_detalles()}, Condición: {self.condicion_ingrediente}"

#clase hija 2 tomate
class Tomate(Ingredientes):

    def __init__(self, nombre, salud, condicion):
        super().__init__(nombre, salud)
        self.condicion_ingrediente = condicion

    def cambiar_condicion(self, nueva_condicion):
        self.condicion_ingrediente = nueva_condicion

    def mostrar_detalles(self):
        return f"{self.ver_detalles()}, Condición: {self.condicion_ingrediente}"



class Pasta:

    def __init__(self, nombre):
        self.nombre_plato = nombre
        self.nivel_coccion = 0

    def cocinar(self):
        self.nivel_coccion += 25
        if self.nivel_coccion > 100:
            self.nivel_coccion = 100

    def get_nivel_coccion(self):
        return self.nivel_coccion