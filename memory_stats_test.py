from memory_stats import *

# Escribe aquí una función de prueba por ejercicio (test_lee_partidas, ...) y llámalas desde
# el bloque de abajo con los parámetros de los «Resultados esperados» del README.
def test_lee_partidas(ruta):

    partidas = lee_partidas(ruta)

    print("TEST lee_partidas")
    print(f"Número de partidas leidas: {len(partidas)}\n")
    print(f"Las dos primeras partidas son: {partidas[:2]}\n")
    print(f"Las dos últimas partidas son: {partidas[-2:]}")

def test_ranking(partidas,  dificultad: Optional[str] = None, n: int = 3):
    rkg = ranking(partidas, dificultad, n)

    print("TEST ranking")
    print(f"Las {n} mejores partidas de dificultad {dificultad} son: \n")

    for jugador, movimientos, segundos in rkg:
        print(f"{jugador} con {movimientos} movimientos en {segundos} segundos.")

    print()

def test_jugador_con_mas_victorias(partidas):
    print(f"TEST jugador_con_mas_victorias\n")
    mejor, victorias = jugador_con_mas_victorias(partidas)
    print(f"El mejor jugador es {mejor} con {victorias} victorias\n")

def test_mejor_tiempo_por_tablero(partidas):
    print("TEST mejor_tiempo_por_tablero")
    mejores = mejor_tiempo_por_tablero(partidas)
    for tablero in sorted(mejores):
        jugador, segundos = mejores[tablero]
        print(f"En el tablero {tablero.filas}x{tablero.columnas} el mejor tiempo es de {jugador} con {segundos} segundos.")
    print()


def test_partidas_por_mes(partidas, jugador: Optional[str] = None):
    print("TEST partidas_por_mes")
    print(f"Las partidas por mes del jugador {jugador} son:")
    meses = partidas_por_mes(partidas, jugador)
    for mes in sorted(meses):
        print(f"{mes}: {meses[mes]}")
    print()

def test_empate_victorias():
    print("TEST jugador_con_mas_victorias (empate)")
    tablero = Tablero(2, 2)
    fecha = datetime(2026, 9, 1, 10, 0)
    partidas = [
        Partida("T1", "Gabriel", fecha, tablero, 3, 2, 30, "FACIL"),
        Partida("T2", "Ana", fecha, tablero, 3, 2, 30, "FACIL"),
    ]
    jugador, victorias = jugador_con_mas_victorias(partidas)
    print(f"El jugador con más victorias es {jugador} con {victorias} partidas terminadas.")


if __name__ == "__main__":
    partidas = lee_partidas("./data/partidas.csv")
    #test_lee_partidas("./data/partidas.csv")
    #test_ranking(partidas, None, 3)
    #test_ranking(partidas, "DIFICIL", 3)
    test_ranking(partidas, "FACIL", 5)
    test_ranking([])
    #test_jugador_con_mas_victorias(partidas)
    #test_jugador_con_mas_victorias([])
    #test_mejor_tiempo_por_tablero(partidas)
    #test_partidas_por_mes(partidas, None)
    #test_partidas_por_mes(partidas, "Bruno Salas")
    #test_partidas_por_mes(partidas, "Nadie")
    test_partidas_por_mes([])
    test_empate_victorias()
