# EJERCICIO 3
# Paloma Collado Mora
#ENUNCIADO: Escribe un programa que pida la temperatura de cada uno de los 7
# días de la semana. Si una temperatura no es un número o no está entre
# -60 y 60 ºC, debe mostrar un error y volver a pedir la de ese día.


temperaturas = [ ]
for dia in range(1, 8):
    while True:
        entrada = input(f"Introduce la temperatura del día {dia} (-60 a 60 ºC): ")
        try:
            temp = float(entrada)
            if -60 <= temp <= 60:
                temperaturas.append(temp)
                break
            else:
                print("Error: La temperatura debe estar entre -60 y 60 ºC.")
        except ValueError:
            print("Error: Debes introducir un número válido.")


media = sum(temperaturas) / len(temperaturas)
tmax = max(temperaturas)
dia_max = temperaturas.index(tmax) + 1
diasbajocero = sum(1 for t in temperaturas if t < 0)


if media < 10:
    mensaje = "Semana fría"
elif media < 25:
    mensaje = "Semana templada"
else:
    mensaje = "Semana calurosa"

print(f"Temperatura media: {media:.2f} ºC")
print(f"Temperatura máxima: {tmax} ºC ")
print(f"Días bajo cero: {diasbajocero}")
print(f"Temperatura máxima: {tmax} ºC el día {dia_max}")
print(mensaje)
