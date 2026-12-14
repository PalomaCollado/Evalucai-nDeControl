# EJERCICIO 4
# Paloma Collado Mora
# Escribe un programa que simule un cajero automático. Primero pide el saldo inicial
# (no puede ser negativo) y después muestra este menú hasta que se elija salir:

while True:
    try:
        saldo = float(input("Saldo inicial (€): "))
        if saldo >= 0:
            break
        else:
            print("Error: el saldo no puede ser negativo.")
    except ValueError:
        print("Error: debes introducir un número.")

operaciones = 0

while True:
    print("1. Ingresar")
    print("2. Retirar")
    print("3. Consultar saldo")
    print("4. Salir")

    opcion = input("Opción: ")
    if opcion == "1":
        while True:
            try:
                cantidad = float(input("Cantidad a ingresar (€): "))
                if cantidad > 0:
                    saldo = saldo + cantidad
                    operaciones = operaciones + 1
                    print("Ingreso realizado.")
                    print("Saldo:", f"{saldo:.2f}", "€")
                    break
                else:
                    print("Error: la cantidad debe ser mayor que 0.")

            except ValueError:
                print("Error: debes introducir un número.")
    elif opcion == "2":
        while True:
            try:
                cantidad = float(input("Cantidad a retirar (múltiplo de 10 €): "))

                if cantidad <= 0 or cantidad % 10 != 0:
                    print("Error: la cantidad debe ser positiva y múltiplo de 10.")
                elif cantidad > saldo:
                    print("Error: saldo insuficiente.")
                else:
                    saldo = saldo - cantidad
                    operaciones = operaciones + 1
                    billetes50 = int(cantidad // 50)
                    resto = cantidad % 50
                    billetes20 = int(resto // 20)
                    resto = resto % 20
                    billetes10 = int(resto // 10)
                    print("Billetes:", billetes50, "de 50 €,",
                          billetes20, "de 20 €,",
                          billetes10, "de 10 €")
                    print("Retirada realizada.")
                    print("Saldo:", f"{saldo:.2f}", "€")
                    break
            except ValueError:
                print("Error: debes introducir un número.")
    elif opcion == "3":
        print("Saldo actual:", f"{saldo:.2f}", "€")
    elif opcion == "4":
        break
    else:
        print("Error: opción no válida.")

print("Operaciones realizadas:", operaciones)
print("Saldo final:", format(saldo, ".2f"), "€")

