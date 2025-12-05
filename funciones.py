import colores
import pygame
from funciones_complementarias import *
from imagenes import *

def tirar_dado(img_dado, fuente_letras, dic_dado, dic_jugador):
    num_dado = random.randint(1,6)
    dic_jugador["posicion"] += num_dado
    dic_dado["tirada"] = num_dado
    dic_dado["texto_dado"] = fuente_letras.render(f"Le salió un {num_dado}", True, colores.COLOR_GRIS)
    if num_dado == 1:
        dic_dado["texto_avance"] = fuente_letras.render(f"Avanza {num_dado} casiilero", True, colores.COLOR_GRIS)
    else:
        dic_dado["texto_avance"] = fuente_letras.render(f"Avanza {num_dado} casiileros", True, colores.COLOR_GRIS)

    match num_dado:
        case 1:
            dic_dado["img_num_dado"] = img_dado["n1"]
        case 2:
            dic_dado["img_num_dado"] = img_dado["n2"]
        case 3:
            dic_dado["img_num_dado"] = img_dado["n3"]
        case 4:
            dic_dado["img_num_dado"] = img_dado["n4"]
        case 5:
            dic_dado["img_num_dado"] = img_dado["n5"]
        case 6:
            dic_dado["img_num_dado"] = img_dado["n6"]

    return dic_dado

def obtener_imagen_casilla(texto, img_casillero):
    img = ""
    if texto == "INICIO":
        img = img_casillero["inicio"]
    elif texto == "-":
        img = img_casillero["perdida"]
    elif texto == "+":
        img = img_casillero["ganancia"]
    elif texto == "?":
        img = img_casillero["trivia"]
    else:
        img = img_casillero["final"]
    return img

def moverse(pantalla, fuente_letras, jugador, preguntas_copia):
    if jugador["posicion"] >= len(tablero):
        jugador["en_juego"] = False
        jugador["posicion"] = len(tablero) - 1
    else:
        casillero = tablero[jugador["posicion"]]
        match casillero:
            case 0:
                ver_pantalla_trivia(pantalla, fuente_letras, jugador, preguntas_copia)
            case 1:
                realizar_accion(realizar_accion_ganar, True, jugador)
            case -1:
                realizar_accion(realizar_accion_perder, False, jugador)

def realizar_accion_pregunta(jugador:dict, preguntas_copia:list, fuente_letras)->bool:
    texto_trivia = {}
    if preguntas_copia == []:
        jugador["en_juego"] = False
    else: 
        pregunta = random.choice(preguntas_copia)
        descartar_pregunta(pregunta, preguntas_copia)
        texto_trivia["texto_pregunta"] = fuente_letras.render(f"{preguntas[pregunta]["pregunta"]}", True, colores.COLOR_GRIS)
        texto_trivia["texto_res_a"] = fuente_letras.render(f"A: {preguntas[pregunta]["respuesta_a"]}", True, colores.COLOR_GRIS)
        texto_trivia["texto_res_b"] = fuente_letras.render(f"B: {preguntas[pregunta]["respuesta_b"]}", True, colores.COLOR_GRIS)
        texto_trivia["texto_res_c"] = fuente_letras.render(f"C: {preguntas[pregunta]["respuesta_c"]}", True, colores.COLOR_GRIS)
        texto_trivia["texto_res_correcta"] = preguntas[pregunta]["respuesta_correcta"]
    return texto_trivia

def ver_pantalla_puntajes(pantalla, fuente_letras, img_salir, rect_salir):
    jugadores = obtener_jugadores()
    mouse_scroll = 0
    flag_juego = True
    flag_pantalla_puntajes = True
    while flag_pantalla_puntajes:
        lista_eventos = pygame.event.get()
        for e_evento in lista_eventos:
            if e_evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if e_evento.type == pygame.MOUSEBUTTONDOWN:
                if rect_salir.collidepoint(e_evento.pos):
                    flag_pantalla_puntajes = False
            if e_evento.type == pygame.MOUSEWHEEL:
                mouse_scroll -= e_evento.y * 20

        pantalla.fill(colores.COLOR_GRIS)
        mouse_scroll = mostrar_todos(pantalla, fuente_letras, jugadores, mouse_scroll)
        pygame.draw.rect(pantalla, colores.COLOR_GRIS, (0, 460, 1100, 140))
        pantalla.blit(img_salir, rect_salir)
        pygame.display.flip()

    return flag_juego

def trazar_figuras(pantalla, rect_res):
    pygame.draw.rect(pantalla, colores.AQUA, rect_res["res_a"])
    pygame.draw.rect(pantalla, colores.AQUA, rect_res["res_b"])
    pygame.draw.rect(pantalla, colores.AQUA, rect_res["res_c"])

def blindear(pantalla, texto_trivia, texto_render, rect):
    pantalla.blit(texto_render["jugador_puntaje"], (490, 10))
    pantalla.blit(texto_trivia["texto_pregunta"], (25, 40))
    pantalla.blit(texto_trivia["texto_res_a"], (25, 80))
    pantalla.blit(texto_trivia["texto_res_b"], (25, 120))
    pantalla.blit(texto_trivia["texto_res_c"], (25, 160))
    pantalla.blit(texto_render["res_a"], rect["res_a"])
    pantalla.blit(texto_render["res_b"], rect["res_b"])
    pantalla.blit(texto_render["res_c"], rect["res_c"])
    pantalla.blit(texto_render["respuesta"], (300, 350))

def renderizar_textos(fuente_letras, jugador):
    texto_render = {}
    texto_render["res_a"] = fuente_letras.render("Respuesta A", True, colores.COLOR_GRIS)
    texto_render["res_b"] = fuente_letras.render("Respuesta B", True, colores.COLOR_GRIS)
    texto_render["res_c"] = fuente_letras.render("Respuesta C", True, colores.COLOR_GRIS)
    texto_render["respuesta"] = fuente_letras.render("", True, colores.COLOR_GRIS)
    texto_render["jugador_puntaje"] = fuente_letras.render(f"Puntaje actual: {jugador["puntaje"]}", True, colores.COLOR_GRIS)
    return texto_render

def trazar_rectangulos():
    rectagulo = {}
    rectagulo["res_a"] = pygame.Rect(300, 200, 170, 30)
    rectagulo["res_b"] = pygame.Rect(300, 240, 170, 30)
    rectagulo["res_c"] = pygame.Rect(300, 280, 170, 30)
    rectagulo["salir"] = pygame.Rect(250, 450, 300, 150)
    return rectagulo

def declarar_variables(texto_trivia):
    pygame.mixer.init()
    dic_trivia = {
        "respuesta_correcta": texto_trivia["texto_res_correcta"],
        "respuesta_jugador": "",
        "respondido_jugador": True,

        "segundos_timer_trivia": "31",
        "fin_tiempo_timer_trivia": False,
        "timer_trivia": pygame.USEREVENT,

        "sonido_trivia": pygame.mixer.Sound("musica_trivia.mp3"),
        "volumen_trivia": 0.20
    }
    pygame.time.set_timer(dic_trivia["timer_trivia"], 1000)
    dic_trivia["sonido_trivia"].set_volume(dic_trivia["volumen_trivia"])
    dic_trivia["sonido_trivia"].play()

    return dic_trivia

def correr_evento_timer(dic_trivia, texto_render, jugador, fuente_letras):
    if dic_trivia["fin_tiempo_timer_trivia"] == False:
        dic_trivia["segundos_timer_trivia"] = int(dic_trivia["segundos_timer_trivia"]) - 1
        if dic_trivia["respondido_jugador"] == False:
            dic_trivia["fin_tiempo_timer_trivia"] = True

        if int(dic_trivia["segundos_timer_trivia"]) == 0:
            dic_trivia["fin_tiempo_timer_trivia"] = True
            dic_trivia["segundos_timer_trivia"] = "--"
            dic_trivia["sonido_trivia"].stop()
            dic_trivia["respondido_jugador"] = False
            texto_render["respuesta"] = fuente_letras.render("¡Se le termino el tiempo! Pierde 3000pts", True, colores.COLOR_ROJO)
            jugador["puntaje"] -= 3000
            texto_render["jugador_puntaje"] = fuente_letras.render(f"Puntaje actual: {jugador["puntaje"]}", True, colores.COLOR_GRIS)                        
        elif int(dic_trivia["segundos_timer_trivia"]) < 11:
            dic_trivia["volumen_trivia"] += 0.05 
            dic_trivia["sonido_trivia"].set_volume(dic_trivia["volumen_trivia"])

def responder_jugador(coordenada, dic_trivia, texto_render, rectagulo, jugador, fuente_letras):
    if dic_trivia["respondido_jugador"]:
        if rectagulo["res_a"].collidepoint(coordenada):
            dic_trivia["respuesta_jugador"] = "a"
        elif rectagulo["res_b"].collidepoint(coordenada):
            dic_trivia["respuesta_jugador"] = "b"
        elif rectagulo["res_c"].collidepoint(coordenada):
            dic_trivia["respuesta_jugador"] = "c"
        
        if dic_trivia["respuesta_jugador"] == dic_trivia["respuesta_correcta"]:
            texto_render["respuesta"] = fuente_letras.render("¡Respuesta correcta! Se le sumo 3000pts", True, colores.COLOR_VERDE)
            jugador["puntaje"] += 3000
            texto_render["jugador_puntaje"] = fuente_letras.render(f"Puntaje actual: {jugador["puntaje"]}", True, colores.COLOR_GRIS)
        else:
            texto_render["respuesta"] = fuente_letras.render("Respuesta incorrecta. Se le resto 3000pts", True, colores.COLOR_ROJO)
            jugador["puntaje"] -= 3000
            texto_render["jugador_puntaje"] = fuente_letras.render(f"Puntaje actual: {jugador["puntaje"]}", True, colores.COLOR_GRIS)
        dic_trivia["sonido_trivia"].stop()
        dic_trivia["respondido_jugador"] = False


def ver_pantalla_trivia(pantalla, fuente_letras, jugador, preguntas_copia):
    texto_trivia = realizar_accion_pregunta(jugador, preguntas_copia, fuente_letras)
    
    # variables
    dic_trivia = declarar_variables(texto_trivia)
    # rectangulos
    rectagulo = trazar_rectangulos()
    # textos
    texto_render = renderizar_textos(fuente_letras, jugador)

    flag_trivia = True
    while flag_trivia:
        for e_evento in pygame.event.get():
            if e_evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if e_evento.type == pygame.USEREVENT:
                if e_evento.type == dic_trivia["timer_trivia"]:
                    correr_evento_timer(dic_trivia, texto_render, jugador, fuente_letras)
            if e_evento.type == pygame.MOUSEBUTTONDOWN:
                responder_jugador(e_evento.pos, dic_trivia, texto_render, rectagulo, jugador, fuente_letras)
                if rectagulo["salir"].collidepoint(e_evento.pos):
                    flag_trivia = False

        pantalla.fill(colores.COLOR_CELESTE)
        trazar_figuras(pantalla, rectagulo)
        blindear(pantalla, texto_trivia, texto_render, rectagulo)
        texto_timer = fuente_letras.render(f"Tiempo: {str(dic_trivia["segundos_timer_trivia"])}", True, colores.COLOR_NEGRO)
        pantalla.blit(texto_timer, (900, 0))
        if dic_trivia["respondido_jugador"] == False:
            pantalla.blit(img_btn["salir"], rectagulo["salir"])
        pygame.display.flip()

def ajustar_dimension_img(img_dado, img_casillero):
    img_casillero["inicio"] = pygame.transform.scale(img_casillero["inicio"], (100, 60))
    img_casillero["perdida"] = pygame.transform.scale(img_casillero["perdida"], (100, 60))
    img_casillero["ganancia"] = pygame.transform.scale(img_casillero["ganancia"], (100, 60))
    img_casillero["trivia"] = pygame.transform.scale(img_casillero["trivia"], (100, 60))
    img_casillero["final"] = pygame.transform.scale(img_casillero["final"], (100, 60))
    img_dado["n1"] = pygame.transform.scale(img_dado["n1"], (110, 100))
    img_dado["n2"] = pygame.transform.scale(img_dado["n2"], (110, 100))
    img_dado["n3"] = pygame.transform.scale(img_dado["n3"], (110, 100))
    img_dado["n4"] = pygame.transform.scale(img_dado["n4"], (110, 100))
    img_dado["n5"] = pygame.transform.scale(img_dado["n5"], (110, 100))
    img_dado["n6"] = pygame.transform.scale(img_dado["n6"], (110, 100))

def ver_pantalla_jugar(pantalla, fuente_letras, dic_jugador):
    # variables
    tablero_juego = ['INICIO', '-', '+', '-', '-', '?', '+', '-', '-', '?', '+', '-', '?', '+', '?', '+', 'FINAL']
    preguntas_copia = lista_preguntas.copy()
    margen_izq = 10
    posicion_jugador = [25, 208]
    conteos_filas = [6, 5, 6]
    y_filas = [230, 335, 455]
    filas = [
        [0, 6, 215],              
        [6, 11, 320],
        [11, len(tablero_juego), 440]
    ]

    # CONSTANTES
    ANCHO_IMAGEN = 100
    ANCHO_LETRA = 15  
    ANCHO_CASILLERO = 120
    
    # texto
    texto_nombre_jugador = fuente_letras.render(dic_jugador["nombre"], True, colores.COLOR_NEGRO)
    texto_puntaje = fuente_letras.render(f"Puntaje actual: {dic_jugador["puntaje"]}", True, colores.COLOR_GRIS)

    segundos = "60"
    fin_tiempo = False
    timer_juego = pygame.USEREVENT
    pygame.time.set_timer(timer_juego, 1000)
    
    # img
    img_btn_salir = img_btn["salir"]
    img_btn_salir = pygame.transform.scale(img_btn_salir, (150, 100))
    rect_salir = pygame.Rect(955, -10, 150, 100)

    # ajustar tamaño imgs
    ajustar_dimension_img(img_dado, img_casillero)

    dic_dado = {
        "img_num_dado": img_dado["n1"],
        "texto_dado": fuente_letras.render("Tire el dado", True, colores.COLOR_GRIS),
        "texto_avance": fuente_letras.render("", True, colores.COLOR_GRIS),
        "tirada": 0
    }

    flag_pantalla_jugar = True
    while flag_pantalla_jugar:
        lista_eventos = pygame.event.get()
        for e_evento in lista_eventos:
            if e_evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if e_evento.type == pygame.USEREVENT:
                if e_evento.type == timer_juego:
                    if fin_tiempo == False:
                        segundos = int(segundos) - 1
                        if int(segundos) == 0:
                            fin_tiempo = True
                            segundos = "--"
                            flag_pantalla_jugar = ver_pantalla_final_juego(pantalla, fuente_letras, dic_jugador)
            if e_evento.type == pygame.MOUSEBUTTONDOWN:
                if rect_salir.collidepoint(e_evento.pos):
                    flag_pantalla_jugar = False
            if e_evento.type == pygame.KEYDOWN:
                if e_evento.key == pygame.K_RETURN:
                    dic_dado = tirar_dado(img_dado, fuente_letras, dic_dado, dic_jugador)
                    moverse(pantalla, fuente_letras, dic_jugador, preguntas_copia)
                    posicion_jugador = obtener_coordenadas_jugador(
                        dic_jugador,
                        conteos_filas,
                        margen_izq,
                        y_filas,
                        ANCHO_CASILLERO,
                    )
                    if dic_jugador["en_juego"]:
                        texto_puntaje = fuente_letras.render(f"Puntaje actual: {dic_jugador["puntaje"]}", True, colores.COLOR_GRIS)
                    else:
                        flag_pantalla_jugar = ver_pantalla_final_juego(pantalla, fuente_letras, dic_jugador)

        pantalla.fill(colores.COLOR_CELESTE)
        for fila in filas:
            inicio = fila[0]
            fin = fila[1]
            y_texto = fila[2]
            x = margen_izq

            i = inicio
            while i < fin:
                texto = tablero_juego[i]
                texto_render = fuente_letras.render(texto, True, colores.COLOR_GRIS)
                ancho_texto = len(texto) * ANCHO_LETRA
                x_texto = x + (ANCHO_CASILLERO // 2) - (ancho_texto // 2)
                pantalla.blit(texto_render, (x_texto, y_texto))

                imagen = obtener_imagen_casilla(texto, img_casillero)
                x_imagen = x + (ANCHO_CASILLERO // 2) - (ANCHO_IMAGEN // 2)
                pantalla.blit(imagen, (x_imagen, y_texto + 40))
                x += ANCHO_CASILLERO

                i += 1
        
        pantalla.blit(texto_nombre_jugador, (10, 10))
        pantalla.blit(texto_puntaje, (490, 10))
        pantalla.blit(dic_jugador["img_jugador"], posicion_jugador)
        pantalla.blit(dic_dado["texto_dado"], (25, 40))
        pantalla.blit(dic_dado["texto_avance"], (25, 65))
        pantalla.blit(dic_dado["img_num_dado"], (25, 100))
        pantalla.blit(img_btn_salir, rect_salir)
        texto_timer = fuente_letras.render(f"Tiempo: {str(segundos)}", True, colores.COLOR_NEGRO)
        pantalla.blit(texto_timer, (900, 200))
        pygame.display.flip()
    
    return flag_pantalla_jugar

def ver_pantalla_final_juego(pantalla, fuente_letras, jugador):
    texto_final = fuente_letras.render(f"Jugador {jugador["nombre"]} ha terminado el juego", True, colores.COLOR_CELESTE)
    texto_puntaje = fuente_letras.render(f"Puntaje final: {jugador["puntaje"]}", True, colores.COLOR_CELESTE)
    # banderas
    flag_pantalla_final_juego = True
    # rectangulos
    rect_confirmar = pygame.Rect(250, 300, 300, 150)    
    # ajustar tamaño imgs
    img_btn["confirmar"] = pygame.transform.scale(img_btn["confirmar"], (300, 150))

    while flag_pantalla_final_juego:
        lista_eventos = pygame.event.get()
        for e_evento in lista_eventos:
            if e_evento.type == pygame.QUIT:
                pygame.quit()
                exit()

            if e_evento.type == pygame.MOUSEBUTTONDOWN:
                if rect_confirmar.collidepoint(e_evento.pos):
                    flag_pantalla_final_juego = False
                    agregar_registro("score.csv", jugador)

        pantalla.fill(colores.COLOR_BLANCO)
        pantalla.blit(texto_final, (350, 50))
        pantalla.blit(texto_puntaje, (350, 90))
        pantalla.blit(img_btn["confirmar"], rect_confirmar)
        pygame.display.flip()

    return flag_pantalla_final_juego

def ver_pantalla_pedir_nombre(pantalla, fuente_letras):
    # variables
    nombre = ""
    dic_jugador = {}
    # texto
    texto_ingresar_nombre = fuente_letras.render("Ingrese un nombre", True, colores.COLOR_GRIS)
    # ajustar tamaño imgs
    img_btn["confirmar"] = pygame.transform.scale(img_btn["confirmar"], (300, 150))
    # rectangulos
    rect_confirmar = pygame.Rect(410, 300, 300, 150)
    # banderas
    flag_pantalla_pedir_nombre = True
    activar_mayuscula = False
    
    while flag_pantalla_pedir_nombre:
        lista_eventos = pygame.event.get()
        for e_evento in lista_eventos:
            if e_evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if e_evento.type == pygame.KEYDOWN:
                if e_evento.key >= 97 and e_evento.key <= 122 and activar_mayuscula:
                    nombre += chr(e_evento.key - 32)
                elif e_evento.key >= 97 and e_evento.key <= 122:
                    nombre += chr(e_evento.key)
                if e_evento.key == 8:
                    copia_nombre = ""
                    for i in range(len(nombre)-1):
                        copia_nombre += nombre[i]
                    nombre = copia_nombre
                if e_evento.key == 1073741881:
                    activar_mayuscula = not activar_mayuscula

            if e_evento.type == pygame.MOUSEBUTTONDOWN:
                if len(nombre) > 0:
                    if rect_confirmar.collidepoint(e_evento.pos):
                        flag_pantalla_pedir_nombre = False

        pantalla.fill(colores.COLOR_CELESTE)
        texto_nombre = fuente_letras.render(nombre, True, colores.COLOR_NEGRO)
        pygame.draw.rect(pantalla, colores.COLOR_BLANCO, (410, 95, 280, 35))
        pantalla.blit(texto_nombre, (420, 100))
        pantalla.blit(texto_ingresar_nombre, (420, 50))
        pantalla.blit(img_btn["confirmar"], rect_confirmar)
        pygame.display.flip()

    # jugador
    dic_jugador["nombre"] = nombre
    dic_jugador["puntaje"] = 15000
    dic_jugador["posicion"] = 0
    dic_jugador["en_juego"] = True
    dic_jugador["flag_juego"] = True
    dic_jugador["img_jugador"] = pygame.image.load("img/jugador.png")
    dic_jugador["img_jugador"] = pygame.transform.scale(dic_jugador["img_jugador"], (100, 110))
    return dic_jugador