import random
from preguntas import *
import colores

lista_preguntas = []
for i in range(len(preguntas)):
    lista_preguntas.append(i)
tablero = ["INICIO", -1, 1, -1, -1, 0, 1, -1, -1, 0, 1, -1, 0, 1, 0, 1, "FINAL"] 
lista_jugadores_leidos = []

def obtener_coordenadas_jugador(jugador, conteos_filas, x_inicio, y_filas, ancho_casillero):
    posicion = jugador["posicion"]
    if posicion >= len(tablero):
        posicion = len(tablero) - 1

    fila = ""
    columna = ""
    if posicion < conteos_filas[0]:
        fila = 0
        columna = posicion
    else:
        pos2 = posicion - conteos_filas[0]
        if pos2 < conteos_filas[1]:
            fila = 1
            columna = pos2
        else:
            pos3 = pos2 - conteos_filas[1]
            fila = 2
            columna = pos3

    x = x_inicio + columna * ancho_casillero
    y = y_filas[fila]
    nueva_posicion = [x, y]
    return nueva_posicion

def formatear_tablero():
    texto_tablero = ""
    for i in range(len(tablero)):
        if tablero[i] == "INICIO":
            texto_tablero += f"{tablero[i]},"
        elif tablero[i] == 0:
            texto_tablero += "?,"
        elif tablero[i] == 1:
            texto_tablero += "+,"
        elif tablero[i] == -1:
            texto_tablero += "-,"
        else:
            texto_tablero += f"{tablero[i]}"

    lista_texto_tablero = texto_tablero.split(",")
    return lista_texto_tablero

def leer_puntajes():
    if lista_jugadores_leidos == []:
        with open("score.csv", "r") as archivo:
            primera_linea = True
            for linea in archivo:
                if primera_linea:
                    primera_linea = False
                    continue
                partes = linea.split(",")

                if partes[1][-1] == "\n":
                    partes[1] = partes[1][:-1]
                jugador = {}
                jugador["nombre"] = partes[0]
                jugador["puntaje"] = partes[1]
                lista_jugadores_leidos.append(jugador)

def obtener_jugadores()->list:
    try:
        leer_puntajes()
    except FileNotFoundError:
        with open("score.csv", "w") as archivo:
            archivo.write("nombre,puntaje\n")
    finally:
        return lista_jugadores_leidos

def mostrar_todos(pantalla, fuente_letras, jugadores, mouse_scroll):
    fila_jugador = 35
    limite_visible = 11

    if len(jugadores) == 0:
        texto_sin_jugadores = fuente_letras.render("No hay puntajes registrados aún...", True, colores.COLOR_CELESTE)
        pantalla.blit(texto_sin_jugadores, (450, 20))
    if len(jugadores) > limite_visible:
        altura_total = len(jugadores) * fila_jugador
        altura_visible = limite_visible * fila_jugador
        max_scroll = altura_total - altura_visible
        if mouse_scroll < 0:
            mouse_scroll = 0
        if mouse_scroll > max_scroll:
            mouse_scroll = max_scroll
    else:
        mouse_scroll = 0
    y_inicial = 80 - mouse_scroll

    texto_titulo_nombre = fuente_letras.render("NOMBRE", True, colores.COLOR_CELESTE)
    pantalla.blit(texto_titulo_nombre, (300, 20))
    texto_titulo_nombre = fuente_letras.render("PUNTAJE", True, colores.COLOR_CELESTE)
    pantalla.blit(texto_titulo_nombre, (600, 20))
    for jugador in jugadores:
        texto_jugador_nombre = fuente_letras.render(f"| {jugador['nombre']} |", True, colores.COLOR_NEGRO)
        pantalla.blit(texto_jugador_nombre, (300, y_inicial))
        texto_jugador_puntaje = fuente_letras.render(f"| {jugador['puntaje']} |", True, colores.COLOR_NEGRO)
        pantalla.blit(texto_jugador_puntaje, (600, y_inicial))
        y_inicial += fila_jugador

    return mouse_scroll


def mostrar_puntaje_actual(jugador):
    print(f"Su puntaje actual es: {jugador["puntaje"]}")

def mostrar_puntaje_resultado(resultado, jugador, respuesta = ""):
    if resultado and respuesta != "":
        print(respuesta)
        mostrar_puntaje_actual(jugador)
    elif resultado:
        print("¡¡Ha ganado 3000pts!!")
        mostrar_puntaje_actual(jugador)
    else:
        print("Ha perdido 3000pts")
        mostrar_puntaje_actual(jugador)

def descartar_pregunta(pregunta, preguntas_copia):
    i = 0
    while i < len(preguntas_copia):
        if preguntas_copia[i] == pregunta:
            preguntas_copia.pop(i)
            break
        i+=1

def verificar_puntaje(jugador):
    if jugador["puntaje"] <= 0:
        jugador["en_juego"] = False

def actualizar_puntos(operador:bool, jugador:dict):
    if operador:
        jugador["puntaje"] += 3000
    else:
        jugador["puntaje"] -= 3000

def realizar_accion_ganar(gana:bool, jugador:dict):
    actualizar_puntos(gana, jugador)

def realizar_accion_perder(pierde:bool, jugador:dict)->bool:
    actualizar_puntos(pierde, jugador)

def realizar_accion(func_accion:callable, operacion:bool, jugador:dict)->bool:
    if operacion:
        func_accion(operacion, jugador)
    else:
        func_accion(operacion, jugador)
        verificar_puntaje(jugador)

def agregar_registro(nombre_archivo:str, jugador:dict):
    lista_jugadores = obtener_jugadores()
    lista_jugadores.append(jugador)
    ordenar_ascendente(lista_jugadores)
    with open(nombre_archivo, "w") as archivo:
        archivo.write("nombre,puntaje\n")
        for jugador in lista_jugadores:
            archivo.write(f"{jugador['nombre']},{jugador['puntaje']}\n")

def swap(i:int, j:int, lista:list):
    auxiliar = lista[i]
    lista[i] = lista[j]
    lista[j] = auxiliar

def ordenar_ascendente(lista:list):
    bandera_swap = True
    while bandera_swap:
        bandera_swap = False
        for i in range(len(lista)-1):
            if int(lista[i]["puntaje"]) < int(lista[i+1]["puntaje"]):
                swap(i, i+1, lista)
                bandera_swap = True
