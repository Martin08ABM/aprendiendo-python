# Primer proyecto en Python
# Juego de adivinar el número
# Practicando la variables, condicionales y f-strings

import random

print("Bienvenido a mi primer proyecto en Python después de mucho tiempo")
print("Hoy jugaremos a adivinar el número\n")
print("En este juego tendrás que adivinar un número entre el 1 y el 10")

numero = random.randint(1, 10)

entrada_usuario = int(input("¿Cuál crees que es el número? "))

if entrada_usuario == numero:
    print("Lo has adivinado")
elif entrada_usuario > numero:
    print(f"Te has pasado, el número era {numero}")
elif entrada_usuario < numero:
    print(f"Te has quedado corto, el número es {numero}")
else:
    print("Carácter no admitido")
