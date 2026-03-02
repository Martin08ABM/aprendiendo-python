###
# EJERCICIOS
###

# Ejercicio 1: Determinar el mayor de dos números
# Pide al usuario que introduzca dos números y muestra un mensaje
# indicando cuál es mayor o si son iguales
print("Ejercicio determinar número mayor")

first_num = int(input("Introduce el primer número: "))
second_num = int(input("Introduce el segundo número: "))

if first_num > second_num:
    print(f"El primer número {first_num} es mayor que el segundo número{second_num}")
elif second_num > first_num:
    print(f"El segundo número {second_num} es mayor que el primer número {first_num}")
elif first_num == second_num:
    print(f"El primer número {first_num} y el segundo número {second_num} son iguales")

# Ejercicio 2: Calculadora simple
# Pide al usuario dos números y una operación (+, -, *, /)
# Realiza la operación y muestra el resultado (maneja la división entre zero)

print("\n Ejercicio calculadora simple")

calc_1 = int(input("Primer número: "))
operator = input("Que operación quieres realizar (+, -, *, /): ")
calc_2 = int(input("Segundo número: "))

if operator == "+":
    print(f"{calc_1} + {calc_2} = ", calc_1 + calc_2)
elif operator == "-":
    print(f"{calc_1} - {calc_2} = ", calc_1 - calc_2)
elif operator == "*":
    print(f"{calc_1} * {calc_2} = ", calc_1 * calc_2)
elif operator == "/":
    print(f"{calc_1} / {calc_2} = ", calc_1 / calc_2)

# Ejercicio 3: Año bisiesto
# Pide al usuario que introduzca un año y determina si es bisiesto.
# Un año es bisiesto si es divisible por 4, excepto si es divisible por 100 pero no por 400.

print("\n Ejercicio saber si es un año bisiesto")

year = int(input("Introduce el año: "))

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(f"{year} es un año bisiesto.")
else:
    print(f"{year} no es un año bisiesto.")


# Ejercicio 4: Categorizar edades
# Pide al usuario que introduzca una edad y la clasifique en:
# - Bebé (0-2 años)
# - Niño (3-12 años)
# - Adolescente (13-17 años)
# - Adulto (18-64 años)
# - Adulto mayor (65 años o más)

print("\n Ejercicio categorizar edades")

age = int(input("Introduce la edad: "))

if age == 0 and age >= 2:
    print("Es un bebé")
elif age == 3 and age >= 12:
    print("Es un niño")
elif age == 13 and age >= 17:
    print("Es un adolecente")
elif age == 18 and age >= 64:
    print("Es un adulto")
else:
    print("Es un adulto mayor")
