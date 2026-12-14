# Piedra, Papel o Tijera

Juego por consola desarrollado en Python, en el que una persona juega contra la computadora.

## Datos del proyecto

| | |
|---|---|
| **Nombre del proyecto** | Piedra, Papel o Tijera |
| **Integrante** | Juan Andrés Rosero Guerra |
| **Carrera** | Ingeniería en Ciberseguridad |
| **Fecha** | 13 de diciembre de 2026 |

## Objetivo del sistema

Aplicar las estructuras lógicas básicas de programación (condicionales, ciclos y funciones) mediante un juego clásico y fácil de entender, organizando el código de forma clara y usando GitHub para el control de versiones.

## Descripción de funcionalidades

- **Pantalla de inicio:** muestra el título del juego dentro de un recuadro.
- **Menú principal:** permite elegir entre dos modos de juego o salir.
- **Modo muerte súbita:** se juega una sola ronda. Si hay empate, la ronda se repite hasta que haya un ganador.
- **Modo 2 de 3:** gana quien llegue primero a 2 victorias, ya sea el jugador o la computadora. Muestra el marcador después de cada ronda. Los empates no cuentan y la ronda se repite.
- **Validación de datos:** si el jugador escribe una opción incorrecta, el programa se la vuelve a pedir.
- **Regreso al menú:** al terminar una partida se puede volver al menú para jugar otro modo.

## Requisitos

- Python 3.8 o superior.

## Cómo ejecutarlo

1. Descarga o clona este repositorio.
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta:

```bash
python piedra_papel_o_tijera.py
```

## Estructura del repositorio

```
├── piedra_papel_o_tijera.py   # Código completo del juego
├── diagramas/                 # Diagramas de funcionalidad y arquitectura
└── README.md                  # Este archivo
```

## Organización del código

| Parte | Funciones |
|---|---|
| Pantallas | `mostrar_titulo`, `pedir_modo`, `mostrar_separador` |
| Lógica del juego | `pedir_jugada`, `elegir_computadora`, `determinar_ganador`, `jugar_ronda` |
| Modos de juego | `jugar_muerte_subita`, `jugar_dos_de_tres` |
| Programa principal | `main` |

## Herramientas utilizadas

- Python
- Visual Studio Code
- GitHub
- RAPTOR (diagramas de flujo)

## Enlaces externos
- https://youtu.be/N5TErs_wj8w
- https://youtu.be/0rPKMXHmyig
