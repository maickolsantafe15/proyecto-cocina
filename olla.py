class Olla:
#constructor con lista 
    def __init__(self):
        self.cantidad = [] 
        

    def agregar(self, ingrediente):
        self.cantidad.append(ingrediente)
        print(f"{ingrediente.nombre_ingrediente} a la olla.")

    def mostrar_cantidad(self):
        print("los ingredientes de la olla son:")
        for item in self.cantidad:

            print("-", item.nombre_ingrediente)