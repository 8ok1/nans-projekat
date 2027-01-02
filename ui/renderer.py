import pygame
import numpy as np

from parameters.params import PARAMS

WIDTH, HEIGHT = 1000, 600
PPM = 50   # piksela po metru

class Renderer:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Modularna vozila")
        self.font = pygame.font.Font(None, 24)
        self.camera_x = 0.0

    def to_screen(self, x, y):
        """Metri (y nagore) -> pikseli (y nadole)."""
        return int((x - self.camera_x) * PPM), int(HEIGHT - y * PPM)

    def draw_terrain(self, terrain):
        for a, b in terrain.segments:
            pygame.draw.line(self.screen, (90, 160, 80),
                             self.to_screen(*a), self.to_screen(*b), 4)

    def draw_body(self, body):
        if body.is_square():
            points = [self.to_screen(*p) for p in body.corners()]
            pygame.draw.polygon(self.screen, (90, 170, 240), points)
        else:
            center = self.to_screen(*body.position)
            radius = int(body.radius * PPM)
            pygame.draw.circle(self.screen, (90, 160, 80), center, radius, 2)

            direction = np.array([np.cos(body.angle), np.sin(body.angle)])
            endpoint = body.position + direction * body.radius
            pygame.draw.line(self.screen, (220, 60, 60),
                             center, self.to_screen(*endpoint), 3)

    def text(self, value, x, y, color=(220, 220, 220)):
        self.screen.blit(self.font.render(value, True, color), (x, y))

    def draw_panel(self, sim):
        self.text("PAUZA" if sim.paused else "RADI", 10, 10, (255, 210, 80))

        for i, name in enumerate(PARAMS):
            selected = i == sim.selected
            color = (255, 210, 80) if selected else (220, 220, 220)
            mark = "> " if selected else "   "
            value = getattr(sim.params, name)
            self.text(f"{mark}{name}: {value}", 10, 35 + i * 20, color)

        self.text("SPACE start/pauza | R reset | strelice parametri | A/D motor",
                  10, HEIGHT - 25)

    def draw(self, bodies, terrain, sim):
        center_x = sum(b.position[0] for b in bodies) / len(bodies)
        self.camera_x = center_x - WIDTH / (2 * PPM)

        self.screen.fill((25, 28, 35))
        self.draw_terrain(terrain)
        for body in bodies:
            self.draw_body(body)
        self.draw_panel(sim)
        pygame.display.flip()