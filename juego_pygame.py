import pygame
from funciones import *

pygame.init()
# CONSTANTES
ANCHO_VENTANA = 1100
ALTO_VENTANA = 600

# Variables

# Crear la pantalla
pantalla = pygame.display.set_mode((ANCHO_VENTANA, ALTO_VENTANA))

# Cargar imgs
img_btn["jugar"] = pygame.transform.scale(img_btn["jugar"], (300, 150))
img_btn["puntajes"] = pygame.transform.scale(img_btn["puntajes"], (300, 150))
img_btn["salir"] = pygame.transform.scale(img_btn["salir"], (300, 150))

# Rectagulos
rect_jugar = pygame.Rect(390, 150, 300, 150)
rect_puntajes = pygame.Rect(390, 300, 300, 150)
rect_salir = pygame.Rect(390, 450, 300, 150)

# Fuente de letra / Font-family
fuente_letras = pygame.font.SysFont("Arial", 15)
fuente_tablero = pygame.font.SysFont("Arcade", 40)

# Seteo un titulo
pygame.display.set_caption("Juego de la vida")

# Bucle principal (manejarlo con un FLAG)
flag_juego = True
while flag_juego:
	lista_eventos = pygame.event.get()
	for e_evento in lista_eventos:
		if e_evento.type == pygame.QUIT:
			flag_juego = False
		if e_evento.type == pygame.MOUSEBUTTONDOWN:
			if rect_jugar.collidepoint(e_evento.pos):
				dic_jugador = ver_pantalla_pedir_nombre(pantalla, fuente_tablero)
				flag_juego = dic_jugador["flag_juego"]
				if flag_juego:
					ver_pantalla_jugar(pantalla, fuente_tablero, dic_jugador)
			if rect_puntajes.collidepoint(e_evento.pos):
				flag_juego = ver_pantalla_puntajes(pantalla, fuente_tablero, img_btn["salir"], rect_salir)
			if rect_salir.collidepoint(e_evento.pos):
				flag_juego = False

	pantalla.fill(colores.COLOR_BLANCO)
	pantalla.blit(img_btn["jugar"], rect_jugar)
	pantalla.blit(img_btn["puntajes"], rect_puntajes)
	pantalla.blit(img_btn["salir"], rect_salir)
	pygame.display.flip()

pygame.quit()