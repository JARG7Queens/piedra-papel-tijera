import random

OPCIONES = ["piedra", "papel", "tijera"]


def pedir_jugada():
    """Pide la jugada al usuario hasta que sea válida."""
    while True:
        jugada = input("Elige piedra, papel o tijera: ").strip().lower()
        if jugada in OPCIONES:
            return jugada
        print("Opción no válida. Intenta de nuevo.")


def elegir_computadora():
    """La computadora elige una opción al azar."""
    return random.choice(OPCIONES)


def determinar_ganador(jugador, computadora):
    """Devuelve 'empate', 'jugador' o 'computadora'."""
    if jugador == computadora:
        return "empate"
    if (
        (jugador == "piedra" and computadora == "tijera")
        or (jugador == "papel" and computadora == "piedra")
        or (jugador == "tijera" and computadora == "papel")
    ):
        return "jugador"
    return "computadora"


def jugar_ronda():
    jugador = pedir_jugada()
    computadora = elegir_computadora()
    print(f"Tú elegiste: {jugador}")
    print(f"La computadora eligió: {computadora}")

    resultado = determinar_ganador(jugador, computadora)
    if resultado == "empate":
        print("¡Empate!")
    elif resultado == "jugador":
        print("¡Ganaste esta ronda!")
    else:
        print("La computadora gana esta ronda.")


def main():
    print("=== PIEDRA, PAPEL O TIJERA ===")
    jugar_ronda()


if __name__ == "__main__":
    main()