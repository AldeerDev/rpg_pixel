import pygame


class Platform(pygame.sprite.Sprite):

    def __init__(self, x, y, ancho, alto):
        super().__init__()

        self.image = pygame.Surface((ancho, alto))
        self.image.fill((55, 50, 58))

        self.rect = self.image.get_frect(topleft=(x, y))
