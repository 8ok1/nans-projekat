import pygame
import numpy as np

WIDTH, HEIGHT = 1000, 600
PPM = 50   # piksela po metru


class Renderer:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Modularna vozila")

    def to_screen(self, x, y):
        """Metri (y nagore) -> pikseli (y nadole)."""
        return int(x * PPM), int(HEIGHT - y * PPM)

    def draw_terrain(self, terrain):
        for a, b in terrain.segments:
            start = self.to_screen(a[0], a[1])
            end = self.to_screen(b[0], b[1])

            pygame.draw.line(self.screen,(90, 160, 80), start, end,4)

    def draw_body(self, body):
        if body.is_square():
            points = [self.to_screen(*p) for p in body.corners()]
            pygame.draw.polygon(self.screen, (90, 170, 240), points)
        else:
            center = self.to_screen(*body.position)
            radius = int(body.radius * PPM)

            pygame.draw.circle(
                self.screen,
                (90, 160, 80),
                center,
                radius,
                2
            )

            direction = np.array([
                np.cos(body.angle),
                np.sin(body.angle)
            ])

            endpoint = body.position + direction * body.radius

            pygame.draw.line(
                self.screen,
                (220, 60, 60),
                center,
                self.to_screen(*endpoint),
                3
            )

    def draw(self, bodies, terrain):
        self.screen.fill((25, 28, 35))

        self.draw_terrain(terrain)
        for body in bodies:
            self.draw_body(body)
        pygame.display.flip()