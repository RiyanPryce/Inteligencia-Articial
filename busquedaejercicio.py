# ==========================================
# BÚSQUEDA POR ESCALADA SIMPLE
# ==========================================

# Mapa de la ciudad
# 15 = obstáculo / tráfico pesado
# 0  = trabajo

mapa_ciudad = [
    [10, 9, 15, 7, 6, 5],
    [15, 8, 7, 6, 5, 4],
    [8, 7, 15, 15, 4, 15],
    [7, 6, 5, 15, 3, 2],
    [6, 15, 4, 3, 2, 1],
    [5, 4, 3, 2, 1, 0]
]

FILAS = len(mapa_ciudad)
COLS = len(mapa_ciudad[0])

OBSTACULO = 15


# ==========================================
# OBTENER VECINOS
# ==========================================
def obtener_vecinos(pos):

    f, c = pos

    candidatos = [
        (f - 1, c),   # arriba
        (f + 1, c),   # abajo
        (f, c - 1),   # izquierda
        (f, c + 1)    # derecha
    ]

    vecinos = []

    for nf, nc in candidatos:

        if 0 <= nf < FILAS and 0 <= nc < COLS:

            if mapa_ciudad[nf][nc] != OBSTACULO:
                vecinos.append((nf, nc))

    return vecinos


# ==========================================
# ESCALADA SIMPLE
# ==========================================
def escalada_simple(inicio, objetivo):

    actual = inicio

    camino = [actual]

    visitados = set()
    visitados.add(actual)

    while actual != objetivo:

        valor_actual = mapa_ciudad[actual[0]][actual[1]]

        vecinos = obtener_vecinos(actual)

        movio = False

        print(f"\nPosición actual: {actual}")
        print(f"Valor actual: {valor_actual}")

        for vecino in vecinos:

            if vecino in visitados:
                continue

            valor_vecino = mapa_ciudad[vecino[0]][vecino[1]]

            print(f"Evaluando vecino {vecino} -> valor {valor_vecino}")

            # Escalada simple:
            # toma el PRIMER vecino mejor
            if valor_vecino < valor_actual:

                print(f"Movimiento realizado hacia {vecino}")

                actual = vecino

                camino.append(actual)

                visitados.add(actual)

                movio = True

                break

        # Óptimo local
        if not movio:

            print("\nATASCADO")
            print("No existe vecino mejor.")
            print("El algoritmo cayó en un ÓPTIMO LOCAL.")

            return camino, False

    print("\n¡LLEGAMOS AL TRABAJO!")

    return camino, True


# ==========================================
# IMPRIMIR MAPA
# ==========================================
def imprimir_mapa(camino):

    print("\n====== MAPA FINAL ======\n")

    for f in range(FILAS):

        fila = ""

        for c in range(COLS):

            if (f, c) == camino[0]:
                fila += " C "

            elif (f, c) == (5, 5):
                fila += " T "

            elif (f, c) in camino:
                fila += " * "

            elif mapa_ciudad[f][c] == OBSTACULO:
                fila += " X "

            else:
                fila += f"{mapa_ciudad[f][c]:2d} "

        print(fila)

    print("\nC = Casa")
    print("T = Trabajo")
    print("* = Camino")
    print("X = Obstáculo")


# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================

inicio = (0, 0)
objetivo = (5, 5)

camino, exito = escalada_simple(inicio, objetivo)

imprimir_mapa(camino)

print(f"\nCamino recorrido: {camino}")
print(f"Pasos totales: {len(camino) - 1}")