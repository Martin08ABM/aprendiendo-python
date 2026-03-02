# Ejercicio para practicar los bucles While

import random

numero = random.randint(0, 100)

while True:
    try:
        entrada = int(input("Escribe el número para adivinar: "))

        if entrada > numero:
            print("Te pasaste, bájale un poco")
        elif entrada < numero:
            print("Te quedaste corto, súbele un poco")
        else:
            print("Lo adivinaste!")
            break

    except ValueError:
        print("Introduce un número válido")
        continue