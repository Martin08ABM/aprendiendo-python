# Generador de contraseñas básico con Python

import random

# Explicación del funcionamiento
print("GENERADOR DE CONTRASEÑAS CON PYTHON")
print("Ahora tendrás que responder unas preguntas para hacer la contraseña\n")

# Preguntas para personalización de la contraseña por parte del usuario
largo = int(input("Cuantos carácteres quieres que tenga la contraseña: "))
entrada_minusculas = input("Quieres que tenga minúsculas (si/no): ")
entrada_mayusculas = input("Quieres que tenga mayúsculas (si/no): ")
entrada_numeros = input("Quieres que tenga números (si/no): ")
entrada_caracteres_especiales = input("Quieres que tenga carácteres especiales (si/no), @#$%&/()=!*<>-:;.,{}[]: ")

# Listas con todos los carácteres
minusculas = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
mayusculas = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
numeros = ["0","1","2","3","4","5","6","7","8","9"]
especiales = ["@","#","$","%","&","/","(",")","=","!","*","<",">","-",":",";",".",",","{","}","[","]"]

# Posibilidades de contraseñas según las peticiones del usuario
conjunto = []

if entrada_minusculas == "si":
    conjunto += minusculas
if entrada_mayusculas == "si":
    conjunto += mayusculas
if entrada_numeros == "si":
    conjunto += numeros
if entrada_caracteres_especiales == "si":
    conjunto += especiales

if not conjunto:
    print("Tienes que elegir al menos un tipo de carácter")
else:
    generador = "".join(random.choices(conjunto, k=largo))
    print(f"Tu contraseña: {generador}")

# Enseñar contraseña generada
print(f"La contraseña que se ha generado es: {generador}\nAcuerdate de guardarla en algún lugar seguro que esto solo las genera, no las guarda")
