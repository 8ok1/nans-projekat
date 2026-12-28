import pygame

WIDTH, HEIGHT = 1000, 600
PPM = 50   # piksela po metru


class Renderer:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Modularna vozila")

    def to_screen(self, x, y):
        """Metri (y nagore) -> pikseli (y nadole)."""
        return int(x * PPM), int(HEIGHT - y * PPM)

    def draw(self, body, ground_y):
        self.screen.fill((25, 28, 35))

        points = [self.to_screen(*p) for p in body.corners()]
        pygame.draw.polygon(self.screen, (90, 170, 240), points)

        pygame.draw.line(self.screen, (200, 200, 200),
                         self.to_screen(0, ground_y), self.to_screen(20, ground_y), 3)
        pygame.display.flip()