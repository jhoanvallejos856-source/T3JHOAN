def mostrar_matriz(matriz):
    for fila in matriz:
        print(*fila)
    print()


def imprimir_solucion(laberinto, camino):

    sol = [[0 for _ in range(len(laberinto))]
           for _ in range(len(laberinto))]

    for f, c in camino:
        sol[f][c] = '*'

    fi, fj = 0, 0
    ii, ij = 8, 0

    sol[fi][fj] = 'F'
    sol[ii][ij] = 'I'

    print("\nMATRIZ SOLUCIÓN (camino marcado con *)")
    print("=" * 50)

    for fila in sol:
        fila_str = ""

        for c in fila:
            if c == 'F':
                fila_str += f"{'F':>4}"
            elif c == 'I':
                fila_str += f"{'I':>4}"
            elif c == '*':
                fila_str += f"{'*':>4}"
            else:
                fila_str += f"{c:>4}"

        print(fila_str)

    print()


laberinto = [
    ['F', 1, 1, 1, 0, 1, 1, 1, 1],
    [-2, 0, 0, -1, 0, 1, 0, 1, 0],
    [1, 1, 0, 1, 1, 1, 0, 1, 0],
    [0, 1, 0, -1, 0, 0, 0, -1, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 0],
    [-1, 0, 0, 0, 0, 0, 0, 1, 1],
    [1, 1, 1, 1, -1, 1, 1, 1, 0],
    [1, 0, 0, 1, 0, 1, 0, 1, 0],
    ['I', 1, -1, 1, 1, 1, 0, 1, 1]
]

n = len(laberinto)

inicio = (8, 0)
fin = (0, 0)

vidas_iniciales = 3

# Orden solicitado:
# abajo, derecha, arriba, izquierda
movimientos = [
    (1, 0),
    (0, 1),
    (-1, 0),
    (0, -1)
]

camino = []


def es_valido(f, c, visitados):

    if not (0 <= f < n and 0 <= c < n):
        return False

    if (f, c) in visitados:
        return False

    if laberinto[f][c] == 0:
        return False

    return True


def backtracking(f, c, vidas, visitados):

    camino.append((f, c))
    visitados.add((f, c))

    print(
        f"Visitando ({f},{c}) "
        f"Valor={laberinto[f][c]} "
        f"Vidas={vidas}"
    )

    if (f, c) == fin:
        return True

    for df, dc in movimientos:

        nf = f + df
        nc = c + dc

        if es_valido(nf, nc, visitados):

            celda = laberinto[nf][nc]

            nuevas_vidas = vidas

            if celda == -1:
                nuevas_vidas -= 1

            elif celda == -2:
                nuevas_vidas -= 2

            # Debe quedar al menos 1 vida
            if nuevas_vidas >= 1:

                if backtracking(
                    nf,
                    nc,
                    nuevas_vidas,
                    visitados
                ):
                    return True

    camino.pop()
    visitados.remove((f, c))

    return False


print("=" * 50)
print("LABERINTO ORIGINAL")
print("=" * 50)

mostrar_matriz(laberinto)

visitados = set()

encontrado = backtracking(
    inicio[0],
    inicio[1],
    vidas_iniciales,
    visitados
)

print("\n" + "=" * 50)

if encontrado:

    print("EL RATÓN LOGRÓ LLEGAR A LA SALIDA")
    print("=" * 50)

    print("\nCamino encontrado (fila, col):")

    vidas = 3

    for i, (f, c) in enumerate(camino):

        celda = laberinto[f][c]

        if celda == -1:
            vidas -= 1

        elif celda == -2:
            vidas -= 2

        print(
            f"{i+1:>2}. ({f},{c}) = {celda} "
            f"| Vidas restantes: {vidas}"
        )

    imprimir_solucion(laberinto, camino)

else:

    print("NO EXISTE UN CAMINO VÁLIDO")