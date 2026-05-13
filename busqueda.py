import random

# Mapa de la ciudad (cuadrícula 6x6)
# Cada celda tiene una "distancia estimada al trabajo"
# El objetivo es llegar a la celda con valor 0 (trabajo)

mapa_ciudad = [
    [10, 9, 8, 7, 6, 5],
    [9, 8, 7, 6, 5, 4],
    [8, 7, 15, 15, 4, 3],   # 15 = obstáculo (tráfico pesado)
    [7, 6, 15, 2, 3, 2],
    [6, 5, 4, 3, 2, 1],
    [5, 4, 3, 2, 1, 0]      # (5,5) = trabajo
]

FILAS = len(mapa_ciudad)
COLS = len(mapa_ciudad[0])

OBSTACULO = 15


def obtener_vecinos(pos):
    """
    Retorna vecinos válidos:
    arriba, abajo, izquierda y derecha.
    """
    f, c = pos

    candidatos = [
        (f - 1, c),  # arriba
        (f + 1, c),  # abajo
        (f, c - 1),  # izquierda
        (f, c + 1)   # derecha
    ]

    vecinos = []

    for nf, nc in candidatos:
        if 0 <= nf < FILAS and 0 <= nc < COLS:
            if mapa_ciudad[nf][nc] != OBSTACULO:
                vecinos.append((nf, nc))

    return vecinos


def escalada_simple(inicio, objetivo):
    """
    Algoritmo de búsqueda por escalada simple.
    """

    actual = inicio
    camino = [actual]
    visitados = set()

    while actual != objetivo:

        valor_actual = mapa_ciudad[actual[0]][actual[1]]

        vecinos = obtener_vecinos(actual)

        movio = False

        for vecino in vecinos:

            if vecino in visitados:
                continue

            valor_vecino = mapa_ciudad[vecino[0]][vecino[1]]

            # Escalada simple:
            # toma el PRIMER vecino que mejore
            if valor_vecino < valor_actual:

                print(
                    f"Posición {actual} (valor={valor_actual}) "
                    f"-> mover a {vecino} (valor={valor_vecino})"
                )

                actual = vecino
                camino.append(actual)
                visitados.add(actual)

                movio = True
                break

        # Si ningún vecino mejora => óptimo local
        if not movio:

            print(f"\nATASCADO en {actual} (valor={valor_actual})")
            print("Ningún vecino mejora la posición actual.")
            print("Esto es un ÓPTIMO LOCAL.")

            return camino, False

    print(f"\n¡Llegamos al trabajo!")
    return camino, True


def imprimir_mapa(camino):
    """
    Muestra el mapa con el camino recorrido.
    """

    print("\n--- Mapa de la ciudad ---")

    for f in range(FILAS):

        fila_str = ""

        for c in range(COLS):

            if (f, c) == camino[0]:
                fila_str += " C "      # Casa

            elif (f, c) == (5, 5):
                fila_str += " T "      # Trabajo

            elif (f, c) in camino:
                fila_str += " * "

            elif mapa_ciudad[f][c] == OBSTACULO:
                fila_str += " X "

            else:
                fila_str += f"{mapa_ciudad[f][c]:2d} "

        print(fila_str)

    print("\n(C = Casa, T = Trabajo, * = Camino, X = Obstáculo)\n")


# Programa principal

inicio = (0, 0)
objetivo = (5, 5)

camino, exito = escalada_simple(inicio, objetivo)

imprimir_mapa(camino)

if exito:
    print(f"Pasos totales: {len(camino) - 1}")
else:
    print("El algoritmo no encontró una ruta completa.")
    print("Posible solución: usar escalada de máximo pendiente o A*.")