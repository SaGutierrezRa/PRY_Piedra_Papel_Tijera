# MODELO: los datos y las reglas del juego

import random

# Opciones válidas
OPCIONES = ["piedra", "papel", "tijera"]

# Marcador
puntos_usuario = 0
puntos_computador = 0
empates = 0


# Convierte el número del menú en la jugada
def convertir_jugada(numero):
    if numero == "1":
        return "piedra"
    elif numero == "2":
        return "papel"
    elif numero == "3":
        return "tijera"
    else:
        return ""  # vacío significa que no es válida


# El computador elige al azar
def jugada_computador():
    return random.choice(OPCIONES)


# Compara las jugadas, suma el punto y dice quién ganó
def determinar_ganador(usuario, computador):
    global puntos_usuario, puntos_computador, empates

    if usuario == computador:
        empates = empates + 1
        return "Empate"
    elif (
        (usuario == "piedra" and computador == "tijera")
        or (usuario == "papel" and computador == "piedra")
        or (usuario == "tijera" and computador == "papel")
    ):
        puntos_usuario = puntos_usuario + 1
        return "Ganaste"
    else:
        puntos_computador = puntos_computador + 1
        return "Ganó el computador"
