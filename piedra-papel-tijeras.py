jugador1 = input("¡Hola Jugador1! ¿Que eliges? ¿Piedra, papel o tijeras?: ")
jugador2 = input("¡Hola Jugador2! ¿Que eliges? ¿Piedra, papel o tijeras?: ")

if jugador1 == jugador2:
    print("Empate")
elif (jugador1 == "piedra" and jugador2 == "tijeras") or (jugador1 == "papel" and jugador2 == "piedra") or (jugador1 == "tijeras" and jugador2 == "papel"):
    print("Ha ganado el Jugador 1")
else:
    print("Ha ganado el Jugador 2") 