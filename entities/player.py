import pygame

from settings import (
    ANCHO_JUGADOR,
    ALTO_JUGADOR,
    VELOCIDAD_JUGADOR,
    VELOCIDAD_SALTO,
    COLOR_JUGADOR,
    GRAVEDAD
)


class Player(pygame.sprite.Sprite):

    def __init__(self, x, y):
        super().__init__()

        self.image = pygame.Surface((ANCHO_JUGADOR, ALTO_JUGADOR))

        self.image.fill(COLOR_JUGADOR)
        
        self.rect = self.image.get_frect(topleft=(x, y))

        self.velocidad = VELOCIDAD_JUGADOR

        self.velocidad_y = 0

        self.gravedad = GRAVEDAD

        self.en_suelo = False

    def mover(self, dt):
        teclas = pygame.key.get_pressed()

        direccion = 0

        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            direccion -= 1

        if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            direccion += 1

        self.rect.x += direccion * self.velocidad * dt

    def aplicar_gravedad(self, dt):
        self.posicion_anterior_y = self.rect.y
        self.velocidad_y += self.gravedad * dt
        self.rect.y += self.velocidad_y * dt

    def saltar(self):
        if self.en_suelo:
            self.velocidad_y = VELOCIDAD_SALTO
            self.en_suelo = False

    def comprobar_colisiones_verticales(self, plataformas):
        self.en_suelo = False

        for plataforma in plataformas:

            if self.rect.colliderect(plataforma.rect):

                if self.velocidad_y > 0:
                    self.rect.bottom = plataforma.rect.top
                    self.velocidad_y = 0
                    self.en_suelo = True

                elif self.velocidad_y < 0:
                    self.rect.top = plataforma.rect.bottom
                    self.velocidad_y = 0