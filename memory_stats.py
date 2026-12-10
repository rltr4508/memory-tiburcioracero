"""Hito M3 — Memory. Estadísticas de las partidas.

Completa las cinco funciones. Este módulo tiene el mismo formato que el examen práctico y
que el Control 2 (que usa datos muy parecidos a éstos, pero no idénticos): un CSV, dos
NamedTuple obligatorias y funciones que leen, filtran, agregan y ordenan esos datos.
NO cambies los nombres de las funciones, sus parámetros ni
los campos de las NamedTuple: el motor usa `lee_partidas` y `ranking` para pintar la
clasificación al terminar una partida.

Puedes añadir todas las funciones auxiliares que quieras. Escribe sus pruebas en
memory_stats_test.py y ejecuta ese módulo para probarlas.
"""

import csv
from datetime import datetime
from typing import NamedTuple, Optional

Tablero = NamedTuple("Tablero", [
    ("filas", int),
    ("columnas", int),
])

Partida = NamedTuple("Partida", [
    ("id_partida", str),
    ("jugador", str),
    ("fecha", datetime),
    ("tablero", Tablero),
    ("movimientos", int),
    ("parejas", int),
    ("segundos", int),
    ("dificultad", str),
])

def esta_terminada(partida: Partida) -> bool:
    total = partida.tablero.filas * partida.tablero.columnas//2

    return partida.parejas == total


def lee_partidas(ruta: str) -> list:
    """Ejercicio 1."""

    partidas = []

    with open(ruta, encoding='utf-8') as f:
        
        lector = csv.reader(f)
        next(lector)

        for id_partida, jugador, fecha, filas, columnas, movimientos, parejas, segundos, dificultad in lector:
            
            fecha = datetime.strptime(fecha, "%Y-%m-%d %H:%M")
            tablero = Tablero(int(filas), int(columnas))
            
            info = Partida(id_partida, jugador, fecha, tablero, int(movimientos), int(parejas), int(segundos), dificultad)
            partidas.append(info)

    return partidas


def ranking(partidas: list, dificultad: Optional[str] = None, n: int = 3) -> list:
    """Ejercicio 2."""

    candidatas = []

    for p in partidas:
        
        if esta_terminada(p) and (dificultad is None or p.dificultad == dificultad):
            candidatas.append(p)

    orden = sorted(candidatas, key=lambda m: (m.movimientos, m.segundos, m.fecha))

    res= []

    for p in orden[:n]:
        res.append((p.jugador, p.movimientos, p.segundos))

    return res


def jugador_con_mas_victorias(partidas: list) -> tuple:
    """Ejercicio 3."""

    victorias = {}

    for p in partidas:
        
        if esta_terminada(p):
            victorias[p.jugador] = victorias.get(p.jugador, 0) + 1

    if not victorias:
        return (None, 0)

    orden = sorted(victorias.items(), key=lambda m: (-m[1], m[0]))
    return orden[0]


def mejor_tiempo_por_tablero(partidas: list) -> dict:
    """Ejercicio 4."""

    mejor = {}

    for p in sorted(partidas, key=lambda p: p.fecha):
        
        if esta_terminada(p):
            actual = mejor.get(p.tablero)
            
            if actual is None or p.segundos < actual[1]:
                mejor[p.tablero] = (p.jugador, p.segundos)
    
    return mejor


def partidas_por_mes(partidas: list, jugador: Optional[str] = None) -> dict:
    """Ejercicio 5."""

    meses = {}
    for p in partidas:
        if jugador is None or p.jugador == jugador:
            mes = p.fecha.strftime("%Y-%m")
            meses[mes] = meses.get(mes, 0) + 1
    return meses
