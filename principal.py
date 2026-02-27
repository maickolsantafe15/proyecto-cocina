from cuchillo import Cuchillo
from ingredientes import Tomate, Cebolla, Pasta
from cocina import Cocina
from olla import Olla

cocina = Cocina()
cocina.verificar_ingredientes()

# Crear ingredientes
tomate = Tomate("Tomate", 100, "Crudo")
cebolla = Cebolla("Cebolla", 100, "Cruda")
pasta = Pasta("Pasta")

# Crear cuchillo
mi_cuchillo = Cuchillo(100, 20)

print(mi_cuchillo.tiene_filo())
mi_cuchillo.atributos()

olla = Olla()

# Bucle para cortar la cebolla
while cebolla.get_salud() > 0:
    print("1. Cortar")
    print("2. Afilar Cuchillo")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        daño = mi_cuchillo.daño()
        nueva_salud = cebolla.get_salud() - daño
        cebolla.set_salud(nueva_salud)
        print(f"Salud de la cebolla: {cebolla.get_salud()}")
        
        if cebolla.get_salud() <= 0:
            cebolla.cortar_final()
            cebolla.cambiar_condicion("Picada")
            break

    elif opcion == "2":
        mi_cuchillo.afilar()

    else:
        print("Opción inválida")

# Bucle para cortar el tomate
while tomate.get_salud() > 0:
    print("1. Cortar ")
    print("2. Afilar Cuchillo")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        daño = mi_cuchillo.daño()
        nueva_salud = tomate.get_salud() - daño
        tomate.set_salud(nueva_salud)
        print(f"Salud del tomate: {tomate.get_salud()}")
        
        if tomate.get_salud() <= 0:
            tomate.cortar_final()
            tomate.cambiar_condicion("Picado")
            break

    elif opcion == "2":
        mi_cuchillo.afilar()

    else:
        print("Opción inválida")
#meter ingredientes a la olla
print("Ingredientes listos. Van directo a la olla.")

olla.agregar(cebolla)
olla.agregar(tomate)

print("siguiente reto cocinar la pasta")
#cocer pasra
while pasta.get_nivel_coccion() < 100:
    print(f"Cocción actual: {pasta.get_nivel_coccion()}%")
    seguir = input("¿Deseas seguir este combate? (si/no): ")

    if seguir.lower() == "si":
        pasta.cocinar()

    elif seguir.lower() == "no":
        print("perdiste :( La pasta quedó cruda. GAME OVER.")
        break

    else:
        print("Opción inválida")
#final
if pasta.get_nivel_coccion() == 100:
    print("La pasta está perfectamente cocida!")
    print("asi son los ingredientes en su estado final:")
    print(f"Cebolla: Salud = {cebolla.get_salud()}, Condición = {cebolla.condicion_ingrediente}")
    print(f"Tomate: Salud = {tomate.get_salud()}, Condición = {tomate.condicion_ingrediente}")
    print(f"Pasta: Cocción = {pasta.get_nivel_coccion()}%")