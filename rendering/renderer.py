import pygame

WIDTH, HEIGHT = 1000, 600
PPM = 50 #PIXEL PER METER

class Renderer:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption('Modularna vozila')

    def to_screen(self, x, y):
        return int(x * PPM), int(HEIGHT - y * PPM) # Y NADOLE U PIXELIMA

    def draw(self, body):
        self.screen.fill((0, 0, 0))

        points = [self.to_screen(*p) for p in body.corners()]
        pygame.draw.polygon(self.screen, (90, 170, 240), points)

        pygame.display.flip()