# EJERCICIO 2
# Paloma Collado Mora

# ENUNCIADO: Una tienda en línea cobra 4,95 € de gastos de envío,
# salvo en dos casos en los que el envío es gratis:
# si el cliente es premium o si la compra es de 50 € o más.
# Escribe un programa que pida el importe de la compra y
# si el cliente es premium (S/N, en mayúscula o minúscula),
# y muestre los gastos de envío y el total a pagar.


try:
    importe = float(input("Importe de la compra (€): "))
    premium = input("¿El cliente es premium? (S/N): ")

    if importe < 0:
        print("Error: el importe no puede ser negativo.")
    else:

        if premium.upper() != "S" and premium.upper() != "N":
            print("Error: debes introducir S o N.")
        elif premium.upper() == "S" or importe >= 50:
            print("Gastos de envío: 0.00 €")
            print("Total a pagar:", f"{importe:.2f}", "€")
        else:
            gastos = 4.95
            total = importe + gastos
            print("Gastos de envío: 4.95 €")
            print("Total a pagar:", f"{total:.2f}", "€")

except ValueError:
    print("Error: debes introducir un número.")




