# El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas

## Proyecto: Piedra, papel o tijera

Es el clásico juego de piedra, papel o tijera, hecho en Python para jugar contra el computador desde la consola. Es mi proyecto integrador de Lógica de Programación.

- **Integrante:** Santiago Paúl Gutiérrez Ramos
- **Materia:** Lógica de Programación (1-IIA-1A)
- **Docente:** Mónica Patricia Salazar Tapia
- **Universidad:** Universidad Internacional del Ecuador (UIDE)
- **Fecha:** 13 de diciembre de 2026

## Introducción

Este juego es mi proyecto integrador de Lógica de Programación. Durante las semanas del curso fui armándolo por partes: primero escogí el programa e hice los diagramas, después configuré GitHub y empecé a programar, y al final lo dejé funcionando completo en la consola.

## Descripción del problema

Hoy la tecnología está en casi todo lo que hacemos, y también cambió la forma en que nos entretenemos. Mucha gente pasa horas trabajando o estudiando frente a una pantalla y casi no se da un respiro. La idea fue hacer algo sencillo que sirva justamente para eso, un juego rápido que se puede abrir en cualquier computador con Python para desconectarse un rato.

Elegí piedra, papel o tijera porque las reglas las conoce todo el mundo, así que me podía enfocar en la lógica. Además lo jugaba de niño para decidir quién hacía algo primero.

- **Entrada:** la jugada del usuario y si quiere seguir jugando o salir.
- **Proceso:** el computador elige al azar y se comparan las dos jugadas con las reglas.
- **Salida:** las jugadas, quién ganó la ronda y el marcador.

## Objetivo del sistema

Hacer un juego de piedra, papel o tijera que permita jugar contra el computador desde la consola, aplicando condicionales, bucles, validación de datos y una organización clara del código con el patrón Modelo-Vista-Controlador (MVC).

## Funcionalidades

- **Menú de opciones:** eliges tu jugada con un número, `1` piedra, `2` papel o `3` tijera.
- **Jugada del computador:** el computador elige la suya al azar con la librería `random`.
- **Decisión del ganador:** el juego aplica las reglas en las 9 combinaciones posibles.
- **Marcador:** lleva la cuenta de tus victorias, las del computador y los empates.
- **Varias rondas:** puedes seguir jugando con `s` o salir con `n`, y al salir ves el marcador final.
- **Validaciones:** si escribes algo que no es 1, 2 o 3, o algo distinto de `s` o `n`, te avisa y vuelve a preguntar. Si presionas Ctrl+C, se despide en lugar de mostrar un error.

## Cómo ejecutarlo

Se necesita tener Python 3. Desde la carpeta del proyecto:

```
python index.py
```

Las reglas son las de siempre: piedra le gana a tijera, tijera le gana a papel y papel le gana a piedra. Si los dos eligen lo mismo, es empate.

## Cómo está organizado

Usé la arquitectura Modelo-Vista-Controlador (MVC), para tener cada cosa en su lugar:

| Archivo | Qué hace |
|---|---|
| `modelo.py` | Guarda las opciones y el marcador, y decide quién gana |
| `vista.py` | Muestra los mensajes y lee lo que escribe el jugador |
| `controlador.py` | Une la vista con el modelo y controla las rondas |
| `index.py` | Inicia el juego |

## Diagramas

### Casos de uso

![Diagrama de casos de uso](diagramas/casos_de_uso.png)

### Diagrama de flujo

![Diagrama de flujo](diagramas/diagrama_flujo.png)

### Arquitectura (MVC)

![Arquitectura MVC](diagramas/arquitectura_mvc.png)

## Qué usé

- Variables y listas
- Condicionales `if`, `elif` y `else`
- Bucles `while`
- Funciones
- `random` para la jugada del computador
- `try` / `except` para que no salga un error si se interrumpe el juego
- Git y GitHub para el control de versiones

## Relación con los contenidos de la materia

- **Unidad 1:** análisis del problema (entrada, proceso y salida) y los diagramas de casos de uso y de arquitectura.
- **Unidad 2:** diagrama de flujo, configuración del entorno con Python y Visual Studio Code, y el repositorio en GitHub.
- **Unidad 3:** variables, condicionales `if`, `elif` y `else` para decidir el ganador, y validación de lo que escribe el usuario.
- **Unidad 4:** bucles `while` para repetir las rondas, listas, funciones y el código ordenado en MVC.

## Cronograma

| Semana | Actividad |
|---|---|
| 1 | Investigar los tipos de diagramas y escoger el programa |
| 2 | Analizar el problema y hacer el diagrama de casos de uso y el de arquitectura (Autónomo 1) |
| 3 | Hacer el diagrama de flujo de una ronda |
| 4 | Configurar Python, Visual Studio Code y el repositorio en GitHub |
| 5 | Programar el modelo y la vista, con las reglas y los mensajes (Autónomo 2) |
| 6 | Programar el controlador, el bucle de rondas, el marcador y las validaciones |
| 7 | Probar el juego, completar el README, subir los diagramas y grabar el video |

## Reflexión sobre el impacto de la tecnología

Puede parecer un juego muy simple, pero me hizo ver que casi cualquier cosa del día a día se puede convertir en un programa si uno la piensa paso a paso. El impacto que busca es pequeño pero real: es un pasatiempo para hacer una pausa activa entre el trabajo o el estudio, parecido a cuando la gente juega ajedrez en el teléfono para despejarse.

También me quedo con que la tecnología depende de cómo la usemos. Bien usada, como en este caso, ayuda a descansar y a compartir un rato, por ejemplo jugando por turnos con alguien más. Y hacer el proyecto me sirvió para entender cómo se construye un software desde la idea hasta que funciona, que es algo que voy a seguir usando en la carrera.

## Video demostrativo

En el video muestro el juego funcionando en la consola y explico el código:

- **Video:** [Ver el video demostrativo](https://mailinternacionaledu-my.sharepoint.com/:v:/r/personal/sagutierrezra_uide_edu_ec/_layouts/15/stream.aspx?id=%2Fpersonal%2Fsagutierrezra_uide_edu_ec%2FDocuments%2FVideos%20Semestre%201%2FProgramaci%C3%B3n%2FGrabaci%C3%B3n%20de%20pantalla%202026-12-06%20232719.mp4&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0&share=cQqCUg9V1oF7Ro6IG5k2TiK7EgUB9xibEXcDM6ZP60GHzJfd-g)

También está en la carpeta `videos` del repositorio.
