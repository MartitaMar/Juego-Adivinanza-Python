

import random


numero_secreto = random.randint(1,101)
intentos = 0
intentos_max = 4
adivinado = False

print("Bienvenidos al juego de la ADIVINANZA")

while not adivinado:
    if not intentos < intentos_max:
        print("GAME OVER")
        break

    entrada = input("Elegi un numero del 1 al 100: ") 
    numero = int(entrada)

    if numero == numero_secreto:
        print("Felicitaciones adivinaste el numero")
        adivinado = True
    elif numero < numero_secreto:
        print("El numero es mayor al ingresado")
    else:
        print("El numero es menor al ingresado")

    intentos += 1

    

    

