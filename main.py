import pygame
import random
from pathlib import Path
from PIL import Image, ImageSequence

pygame.init()
ancho_ventana = 500
alto_ventana = 397
screen = pygame.display.set_mode((ancho_ventana, alto_ventana))
pygame.display.set_caption("Tao Pai Pai Pai")
clock = pygame.time.Clock()
carpeta_proyecto = Path(__file__).resolve().parent
musica_fondo = carpeta_proyecto / "assets" / "Run.mp3"
pygame.mixer.music.load(str(musica_fondo))
pygame.mixer.music.play(-1)
cielo = pygame.image.load(str(carpeta_proyecto / "assets" / "cielo.png"))
montanas = pygame.image.load(str(carpeta_proyecto / "assets" / "montanas.png"))
viento = pygame.image.load(str(carpeta_proyecto / "assets" / "viento.png"))
tao = pygame.image.load(str(carpeta_proyecto / "assets" / "tao.png"))
parajo_path = carpeta_proyecto / "assets" / "Parajo_1.gif"
parajo_frames = []
duraciones_parajo = []
with Image.open(parajo_path) as gif:
    for frame in ImageSequence.Iterator(gif):
        imagen = frame.convert("RGBA")
        superficie = pygame.image.frombytes(
            imagen.tobytes(), imagen.size, "RGBA"
        ).convert_alpha()
        parajo_frames.append(
            pygame.transform.smoothscale(superficie, (60, 60))
        )
        duraciones_parajo.append(max(1, int(frame.info.get("duration", 100))))
mascaras_parajo = [
    pygame.mask.from_surface(frame) for frame in parajo_frames
]

#Obtener la altura y ancho de la imagen
ancho_cielo = cielo.get_width()
#alto_cielo = cielo.get_height()
ancho_montanas = montanas.get_width()
alto_montanas = montanas.get_height()
ancho_viento = viento.get_width()
#alto_viento = viento.get_height()
ancho_tao = tao.get_width()
alto_tao = tao.get_height()
mascara_tao = pygame.mask.from_surface(tao)
ancho_parajo, alto_parajo = parajo_frames[0].get_size()

posicion_x_cielo = posicion_x_montanas = posicion_x_viento =0

velocidad_x_cielo = 1
velocidad_x_montanas =2
velocidad_x_viento = 5

tao_pos_y = 100
tao_pos_x = 200
velocida_tao = 5

temblor = 1
fuente = pygame.font.SysFont(None, 32)
fuente_grande = pygame.font.SysFont(None, 56)
fuente_mensaje = pygame.font.SysFont(None, 24)
estado_juego = "inicio"
puntos = 0
parajos = []
intervalo_parajo_inicial = 1500
intervalo_parajo_minimo = 1100
velocidad_parajo_inicial = 6
velocidad_parajo_maxima = 9
proximo_parajo = 0
tao_pos_y_dibujado = tao_pos_y
inicio_pausa = None

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_x:
                pygame.quit()
                raise SystemExit
            if event.key == pygame.K_p:
                if estado_juego == "jugando":
                    estado_juego = "pausa"
                    inicio_pausa = pygame.time.get_ticks()
                    pygame.mixer.music.pause()
                elif estado_juego == "pausa":
                    ahora = pygame.time.get_ticks()
                    duracion_pausa = ahora - inicio_pausa
                    proximo_parajo += duracion_pausa
                    for parajo_actual in parajos:
                        parajo_actual["inicio_frame"] += duracion_pausa
                    inicio_pausa = None
                    estado_juego = "jugando"
                    pygame.mixer.music.unpause()
            if event.key == pygame.K_SPACE:
                if estado_juego in ("inicio", "colision", "victoria"):
                    estado_juego = "jugando"
                    pygame.mixer.music.stop()
                    pygame.mixer.music.play(-1)
                    puntos = 0
                    parajos = []
                    tao_pos_x = 200
                    tao_pos_y = 100
                    tao_pos_y_dibujado = tao_pos_y
                    proximo_parajo = (
                        pygame.time.get_ticks() + intervalo_parajo_inicial
                    )

    if estado_juego == "jugando":
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            tao_pos_x -= velocida_tao
        if keys[pygame.K_RIGHT]:
            tao_pos_x += velocida_tao
        if keys[pygame.K_UP]:
            tao_pos_y -= velocida_tao
        if keys[pygame.K_DOWN]:
            tao_pos_y += velocida_tao

        tao_pos_x = max(0, min(tao_pos_x, ancho_ventana - ancho_tao))
        tao_pos_y = max(0, min(tao_pos_y, alto_ventana - alto_tao))
        tiembla = random.randint(-temblor,temblor)
        tao_pos_y_dibujado = max(
            0, min(tao_pos_y + tiembla, alto_ventana - alto_tao)
        )

        ahora = pygame.time.get_ticks()
        if ahora >= proximo_parajo:
            parajos.append({
                "x": ancho_ventana,
                "y": random.randint(0, alto_ventana - alto_parajo),
                "frame": 0,
                "inicio_frame": ahora,
            })
            intervalo_actual = max(
                intervalo_parajo_minimo,
                intervalo_parajo_inicial - puntos * 4,
            )
            proximo_parajo = ahora + intervalo_actual

        velocidad_actual = min(
            velocidad_parajo_maxima,
            velocidad_parajo_inicial + puntos // 20,
        )
        tao_rect = pygame.Rect(tao_pos_x, tao_pos_y_dibujado, ancho_tao, alto_tao)
        for parajo_actual in parajos[:]:
            parajo_actual["x"] -= velocidad_actual
            while ahora - parajo_actual["inicio_frame"] >= duraciones_parajo[
                parajo_actual["frame"]
            ]:
                parajo_actual["inicio_frame"] += duraciones_parajo[
                    parajo_actual["frame"]
                ]
                parajo_actual["frame"] = (
                    parajo_actual["frame"] + 1
                ) % len(parajo_frames)

            parajo_rect = pygame.Rect(
                parajo_actual["x"],
                parajo_actual["y"],
                ancho_parajo,
                alto_parajo,
            )
            desplazamiento = (
                parajo_rect.x - tao_rect.x,
                parajo_rect.y - tao_rect.y,
            )
            if tao_rect.colliderect(parajo_rect) and mascara_tao.overlap(
                mascaras_parajo[parajo_actual["frame"]], desplazamiento
            ):
                estado_juego = "colision"
                break
            if parajo_actual["x"] + ancho_parajo < 0:
                parajos.remove(parajo_actual)
                puntos += 1
                if puntos == 100:
                    estado_juego = "victoria"
                    break

    if estado_juego != "pausa":
        posicion_x_cielo -= velocidad_x_cielo
        posicion_x_montanas -= velocidad_x_montanas
        posicion_x_viento -= velocidad_x_viento

        if posicion_x_cielo <= -ancho_cielo:
            posicion_x_cielo = 0
        if posicion_x_montanas <= -ancho_montanas:
            posicion_x_montanas = 0
        if posicion_x_viento <= -ancho_viento:
            posicion_x_viento = 0

    posicion_y_montanas = alto_ventana - alto_montanas

    screen.blit(cielo, (posicion_x_cielo, 0))
    screen.blit(cielo, (posicion_x_cielo+ ancho_cielo,0))
    screen.blit(montanas, (posicion_x_montanas, posicion_y_montanas))
    screen.blit(montanas, (posicion_x_montanas + ancho_montanas , posicion_y_montanas))
    screen.blit(viento, (posicion_x_viento,0))
    screen.blit(viento, (posicion_x_viento+ ancho_viento,0))
    for parajo_actual in parajos:
        screen.blit(
            parajo_frames[parajo_actual["frame"]],
            (parajo_actual["x"], parajo_actual["y"]),
        )
    screen.blit(tao, (tao_pos_x, tao_pos_y_dibujado))

    if estado_juego == "jugando":
        texto_puntos = fuente.render(f"Puntos: {puntos}/100", True, (0, 0, 0))
        screen.blit(texto_puntos, (10, 10))
    if estado_juego == "pausa":
        capa = pygame.Surface((ancho_ventana, alto_ventana), pygame.SRCALPHA)
        capa.fill((255, 255, 255, 170))
        screen.blit(capa, (0, 0))
        texto_puntos = fuente.render(f"Puntos: {puntos}/100", True, (0, 0, 0))
        screen.blit(texto_puntos, (10, 10))
        texto_titulo = fuente_grande.render("Pausa", True, (0, 0, 0))
        texto_mensaje = fuente_mensaje.render(
            "Presiona P para continuar o X para salir",
            True,
            (0, 0, 0),
        )
        screen.blit(texto_titulo, texto_titulo.get_rect(center=(ancho_ventana // 2, 165)))
        screen.blit(texto_mensaje, texto_mensaje.get_rect(center=(ancho_ventana // 2, 220)))
    elif estado_juego not in ("jugando",):
        capa = pygame.Surface((ancho_ventana, alto_ventana), pygame.SRCALPHA)
        capa.fill((0, 0, 0, 170))
        screen.blit(capa, (0, 0))
        if estado_juego == "inicio":
            titulo = "Esquiva los pajaros"
            mensaje = "Presiona ESPACIO para comenzar"
        elif estado_juego == "victoria":
            titulo = "Ganaste!"
            mensaje = "Llegaste a 100 puntos. ESPACIO para jugar otra vez"
        else:
            titulo = "Fin del juego"
            mensaje = "Colisionaste. ESPACIO para reiniciar"
        texto_titulo = fuente_grande.render(titulo, True, (255, 255, 255))
        texto_mensaje = fuente_mensaje.render(mensaje, True, (255, 255, 255))
        texto_puntos = fuente.render(f"Puntos: {puntos}/100", True, (255, 255, 255))
        screen.blit(texto_titulo, texto_titulo.get_rect(center=(ancho_ventana // 2, 145)))
        screen.blit(texto_mensaje, texto_mensaje.get_rect(center=(ancho_ventana // 2, 205)))
        screen.blit(texto_puntos, texto_puntos.get_rect(center=(ancho_ventana // 2, 245)))

    pygame.display.flip()
    clock.tick(60)
