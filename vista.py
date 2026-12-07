# VISTA: lo que el jugador ve y escribe en la consola


def mostrar_menu():
    print("===== Bienvenido a PIEDRA, PAPEL O TIJERA =====")
    print("Elige la opción que quieras jugar:")
    print("1) Piedra 🪨")
    print("2) Papel 📜")
    print("3) Tijera ✂️")


def leer_jugada():
    return input("Tu jugada (1, 2 o 3): ").strip()


def leer_respuesta():
    return input("¿Jugar otra vez? (s/n): ").strip().lower()


def mostrar_error():
    print("Opción no válida, intenta de nuevo.")


# Agrega el emoji solo para mostrarlo en pantalla
def con_emoji(jugada):
    if jugada == "piedra":
        return "piedra 🪨"
    elif jugada == "papel":
        return "papel 📜"
    else:
        return "tijera ✂️"


def mostrar_resultado(usuario, computador, resultado):
    print("Tú elegiste:", con_emoji(usuario))
    print("El computador eligió:", con_emoji(computador))
    print("Resultado:", resultado)


def mostrar_marcador(usuario, computador, empates):
    print("Marcador -> Tú:", usuario, "| Computador:", computador, "| Empates:", empates)


def mostrar_titulo_final():
    print("--- MARCADOR FINAL ---")


def mostrar_despedida():
    print("¡Gracias por jugar!")
