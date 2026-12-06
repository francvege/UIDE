import random

# PASO 1: Generador de contraseñas básico
# Lógica planteada en el diagrama de flujo (Raptor)

# 1. Datos
longitud = int(input("¿De cuántos caracteres quieres la contraseña?: "))

# 2. Variables
password = ""
i = 1

# 3. Ciclo principal segun la longitud
while i <= longitud:
    # Genera un número aleatorio del 1 al 6 (igual que floor(Random * 6) + 1)
    num = random.randint(1, 7)
    
    # Estructura condicional para asignar el carácter correspondiente
    if num == 1:
        password = password + "a"
    elif num == 2:
        password = password + "b"
    elif num == 3:
        password = password + "@"
    elif num == 4:
        password = password + "C"
    elif num == 5:
        password = password + "3"
    elif num == 6:
        password = password + "!"
    else:
        password = password + "$"
        
    # Incremento del contador
    i = i + 1

# 4. Salida del resultado
print("Contraseña generada:", password)


