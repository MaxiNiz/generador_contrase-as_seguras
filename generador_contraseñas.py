import string
import random

longitud = int(input('Ingrese la cantidad de caracteres para su contraseña\n'))
caracteres = string.ascii_letters + string.digits + string.punctuation
contraseña = "".join(random.choice(caracteres) for i in range(longitud))
print(f'La contraseña generada es {contraseña}\n')