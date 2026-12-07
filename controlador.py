# CONTROLADOR: une la vista con el modelo y controla las rondas

import modelo
import vista


def iniciar():
    vista.mostrar_menu()
    seguir = "s"

    while seguir == "s":
        # 1. Pedir la jugada hasta que sea válida
        jugada = modelo.convertir_jugada(vista.leer_jugada())
        while jugada == "":
            vista.mostrar_error()
            jugada = modelo.convertir_jugada(vista.leer_jugada())

        # 2. Jugada del computador y ganador
        jugada_pc = modelo.jugada_computador()
        resultado = modelo.determinar_ganador(jugada, jugada_pc)

        # 3. Mostrar resultado y marcador
        vista.mostrar_resultado(jugada, jugada_pc, resultado)
        vista.mostrar_marcador(modelo.puntos_usuario, modelo.puntos_computador, modelo.empates)

        # 4. Preguntar si sigue (solo acepta s o n)
        seguir = vista.leer_respuesta()
        while seguir != "s" and seguir != "n":
            vista.mostrar_error()
            seguir = vista.leer_respuesta()

    # 5. Marcador final
    vista.mostrar_titulo_final()
    vista.mostrar_marcador(modelo.puntos_usuario, modelo.puntos_computador, modelo.empates)
    vista.mostrar_despedida()
