import random

print("BIENVENIDO AL JUEGO")
while True:
    numero = random.randint(1, 50)#de 1 a 50
    print("NUEVO NUMERO ESCOGIDO")
    stop = input("presiona enter para continuar ")
    while True:
        numero_usuario = int(input("adivina el numero entre 1 y 50: "))
        if numero_usuario == numero:
            print("GANASTE")
            break
        elif numero_usuario < numero:
            print("el numero es mayor")
        else:
            print("el numero es menor")