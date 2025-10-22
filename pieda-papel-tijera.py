ronda = 1
puntosJugador1 = 0
puntosJugador2 = 0

nombre1 = input("Jugador 1 ingrese su nombre: ")
nombre2 = input("Jugador 2 ingrese su nombre: ")



while ronda <=3 :
    print('Esta es la ronda: ', ronda)
    jugador1 = input("¡Hola " + nombre1 + "! ¿qué eliges? ¿piedra, papel o  tijera?: ").lower()


    while  jugador1 not in ("piedra", "papel", "tijera"):
        print(jugador1)
        print("Ingresaste una palabra incorrecta ")
        jugador1 = input( nombre1 + "! ¿qué eliges? ¿piedra, papel o  tijera?: ").lower()


    jugador2 = input("¡Hola " + nombre2 + "! ¿qué eliges? ¿piedra, papel o  tijera?: ").lower()
    
    while  jugador2 not in ("piedra", "papel", "tijera"):
        print(jugador2)
        print("Ingresaste una palabra incorrecta ")
        jugador2 = input( nombre2 + "! ¿qué eliges? ¿piedra, papel o  tijera?: ").lower()




    condicion1 = jugador1 == "piedra" and jugador2 == "tijera"
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 == "tijera" and jugador2 == "papel"



    if(jugador1 == jugador2):
        print('¡Ha sido un empate!')
    elif condicion1 or condicion2 or condicion3:
        puntosJugador1 += 1
        print('Ha ganado:', nombre1, ' sumaste 1 punto')

    else:
        puntosJugador2 += 1
        print('Ha ganado:', nombre2, ' sumaste 1 punto')
    
   
    ronda += 1

if (puntosJugador1 > puntosJugador2):
    print('Felicitaciones: ', nombre1 ,' GANASTE!')
elif (puntosJugador2 > puntosJugador1):
    print('Felicitaciones: ', nombre2 ,' GANASTE!')
else:
    print('Han empatado en puntos')



