# Piedra, papel o tijera

Es el clásico juego de piedra, papel o tijera, hecho en Python para jugar contra el computador desde la consola.

- **Nombre:** Santiago Paúl Gutiérrez Ramos
- **Materia:** Lógica de Programación (1-IIA-1A)
- **Docente:** Mónica Patricia Salazar Tapia
- **Universidad:** Universidad Internacional del Ecuador (UIDE)

## Cómo ejecutarlo

Se necesita tener Python 3. Desde la carpeta del proyecto:

```
python index.py
```

## Cómo se juega

1. Eliges una opción con un número: `1` piedra, `2` papel, `3` tijera.
2. El computador elige la suya al azar.
3. Se muestra quién ganó la ronda y cómo va el marcador.
4. Respondes `s` para seguir jugando o `n` para salir. Al salir se ve el marcador final.

Las reglas son las de siempre: piedra le gana a tijera, tijera le gana a papel y papel le gana a piedra. Si los dos eligen lo mismo, es empate.

## Cómo está organizado

Usé la arquitectura Modelo-Vista-Controlador (MVC), para tener cada cosa en su lugar:

| Archivo | Qué hace |
|---|---|
| `modelo.py` | Guarda las opciones y el marcador, y decide quién gana |
| `vista.py` | Muestra los mensajes y lee lo que escribe el jugador |
| `controlador.py` | Une la vista con el modelo y controla las rondas |
| `index.py` | Inicia el juego |

## Qué usé

- Variables y listas
- Condicionales `if`, `elif` y `else`
- Bucles `while`
- Funciones
- `random` para la jugada del computador
- `try` / `except` para que no salga un error si se interrumpe el juego

## Validaciones

- Si escribes algo que no es 1, 2 o 3, te avisa y vuelve a preguntar.
- En la pregunta de seguir jugando solo acepta `s` o `n`.
- Si presionas Ctrl+C, se despide en lugar de mostrar un error.
