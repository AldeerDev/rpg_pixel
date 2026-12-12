import pygame

from settings import (
    ANCHO_JUGADOR,
    ALTO_JUGADOR,
    VELOCIDAD_JUGADOR,
    COLOR_JUGADOR
)


class Player(pygame.sprite.Sprite):

    def __init__(self, x, y):
        super().__init__()

        self.image = pygame.Surface((ANCHO_JUGADOR, ALTO_JUGADOR))

        self.rect = self.image.get_frect(topleft=(x, y))

        self.velocidad = VELOCIDAD_JUGADOR

    def mover(self, dt):
        teclas = pygame.key.get_pressed()

        direccion = 0

        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            direccion -= 1

        if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            direccion += 1

        self.rect.x += direccion * self.velocidad * dt