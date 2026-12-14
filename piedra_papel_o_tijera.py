import random

OPCIONES = ["piedra", "papel", "tijera"]

# Qué opción vence a cuál: la clave le gana al valor
REGLAS = {
    "piedra": "tijera",
    "papel": "piedra",
    "tijera": "papel",
}

ANCHO_PANTALLA = 44
VICTORIAS_PARA_GANAR = 2  # para el modo "2 de 3"


# ---------- Pantallas ----------

def mostrar_titulo():
    """Pantalla de inicio: el título dentro de un recuadro."""
    titulo = "PIEDRA, PAPEL O TIJERA"
    print()
    print("╔" + "═" * ANCHO_PANTALLA + "╗")
    print("║" + " " * ANCHO_PANTALLA + "║")
    print("║" + titulo.center(ANCHO_PANTALLA) + "║")
    print("║" + " " * ANCHO_PANTALLA + "║")
    print("╚" + "═" * ANCHO_PANTALLA + "╝")


def pedir_modo():
    """Muestra el menú y devuelve '1', '2' o '3'."""
    print()
    print("  Elige un modo de juego:")
    print("    1. Muerte súbita  (una sola ronda)")
    print("    2. 2 de 3         (gana quien llegue a 2 victorias)")
    print("    3. Salir")
    print()
    while True:
        modo = input("  Tu opción (1-3): ").strip()
        if modo in ("1", "2", "3"):
            return modo
        print("  Opción no válida. Escribe 1, 2 o 3.")


def mostrar_separador(texto):
    """Pequeño encabezado para cada parte del juego."""
    print()
    print("─" * ANCHO_PANTALLA)
    print(texto.center(ANCHO_PANTALLA))
    print("─" * ANCHO_PANTALLA)


# ---------- Lógica del juego ----------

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
    if REGLAS[jugador] == computadora:
        return "jugador"
    return "computadora"


def jugar_ronda():
    """Juega una ronda, muestra el resultado y lo devuelve."""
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
    return resultado


# ---------- Modos de juego ----------

def jugar_muerte_subita():
    """Una sola ronda: si hay empate, se repite hasta que alguien gane."""
    mostrar_separador("MUERTE SÚBITA")
    while True:
        resultado = jugar_ronda()
        if resultado != "empate":
            break
        print("En muerte súbita no puede haber empate. ¡Otra vez!\n")

    print()
    if resultado == "jugador":
        print("🏆 ¡GANASTE LA MUERTE SÚBITA!")
    else:
        print("💀 La computadora gana la muerte súbita.")


def jugar_dos_de_tres():
    """Gana quien llegue primero a 2 victorias. Los empates no cuentan."""
    mostrar_separador("MODO 2 DE 3")
    puntos = {"jugador": 0, "computadora": 0}
    numero_ronda = 1

    while (
        puntos["jugador"] < VICTORIAS_PARA_GANAR
        and puntos["computadora"] < VICTORIAS_PARA_GANAR
    ):
        print(f"\n--- Ronda {numero_ronda} ---")
        resultado = jugar_ronda()

        if resultado == "empate":
            print("La ronda se repite.")
            continue

        puntos[resultado] += 1
        numero_ronda += 1
        print(f"Marcador -> Tú: {puntos['jugador']} | Computadora: {puntos['computadora']}")

    print()
    if puntos["jugador"] > puntos["computadora"]:
        print("🏆 ¡GANASTE LA PARTIDA!")
    else:
        print("💀 La computadora ganó la partida.")


# ---------- Programa principal ----------

def main():
    while True:
        mostrar_titulo()
        modo = pedir_modo()

        if modo == "1":
            jugar_muerte_subita()
        elif modo == "2":
            jugar_dos_de_tres()
        else:
            print("\n¡Gracias por jugar! Hasta pronto.")
            break

        input("\nPresiona Enter para volver al menú...")


if __name__ == "__main__":
    main()
