# Lanzador de la app

import controlador

try:
    controlador.iniciar()
except (KeyboardInterrupt, EOFError):
    print("\nJuego interrumpido. ¡Hasta luego!")
