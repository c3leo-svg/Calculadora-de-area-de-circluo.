# Paso 1: Solicitar al usuario que "Ingrese el radio del circulo: " 
          #Asignar variable ingresada a numero float

import math


radio = float(input("Ingrese el radio del circulo: "))

# Paso 2: Hacer el calculo del aera con la furmola de pi.radio2

area = math.pi * (radio**2)


# Paso 3: Mostrar el resultado del area para el radio ingresado

print("El resultado de area del circulo para el radio", radio, "es", area)

