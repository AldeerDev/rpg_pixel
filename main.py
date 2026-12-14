import pygame

from settings import ANCHO, ALTO, FPS, TITULO, COLOR_FONDO
from entities.player import Player

def main():
    pygame.init()

    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption(TITULO)

    reloj = pygame.time.Clock()

    # JUGADOR
    jugador = Player(100, 350)

    all_sprites = pygame.sprite.Group()
    all_sprites.add(jugador)

    ejecutando = True

    while ejecutando:
        # Calculamos el tiempo transcurrido en segundos
        dt = reloj.tick(FPS) / 1000

        # 1. EVENTOS
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                ejecutando = False

            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    ejecutando = False

        # 2. ACTUALIZACION
        # Aquí actualizaremos el jugador
        jugador.mover(dt)

        # 3. Dibujando
        pantalla.fill(COLOR_FONDO)
        all_sprites.draw(pantalla)

        pygame.display.flip()

    pygame.quit()

if __name__ == '__main__':
    main()