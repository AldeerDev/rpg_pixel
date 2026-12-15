from world.platform import Platform


class Level:

    def __init__(self):
        self.plataformas = [
            Platform(0, 480, 2000, 60),
            Platform(250, 380, 180, 20),
            Platform(550, 300, 180, 20),
            Platform(850, 390, 180, 20)
        ]