# EJERCICIO 1
# Paloma Collado Mora
#ENUNCIADO: Escribe un programa que pida los kilómetros recorridos,
# los litros consumidos y el precio del litro de combustible,
# y muestre, con dos decimales


try:
    kilometros = float(input("Kilómetros recorridos: "))
    litros = float(input("Litros consumidos: "))
    precio = float(input("Precio del litro (€): "))

    if kilometros <= 0 or litros < 0 or precio < 0:
        print("Error: los datos introducidos no son válidos.")
    else:
        consumo = (litros / kilometros) * 100
        coste = litros * precio

        print("Consumo:", f"{consumo:.2f}", "litros cada 100 km")
        print("Coste del viaje:", f"{coste:.2f}", "€")

except ValueError:
    print("Error: debes introducir valores numéricos.")

