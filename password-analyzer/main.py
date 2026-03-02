# Password analyzer
# Este script de Python es para saber si tu contraseña es fuerte o débil

import string

user_passwd = input("Introduce tu contraseña: ")

mayus_letters = string.ascii_uppercase
min_letters = string.ascii_lowercase
numbers = string.digits
simbols = string.punctuation

if len(user_passwd) < 8:
    print("Tienes una contraseña demasiado corta \n Cambiala anda y después vuelves a preguntas")

score = 0

if len(user_passwd) >= 8: score += 1
if any(c in mayus_letters for c in user_passwd): score += 1
if any(c in min_letters for c in user_passwd): score += 1
if any(c in numbers for c in user_passwd): score += 1
if any(c in simbols for c in user_passwd): score += 1
if len(user_passwd) > 20: score += 1

if score <= 2:
    print("Contraseña débil")
elif score <= 4:
    print("Contraseña media")
elif score == 5:
    print("Contraseña fuerte")
else:
    print("Contraseña brutal")
