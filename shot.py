import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS, LINE_WIDTH
from typing import Any

class Shot(CircleShape):
    containers: tuple[Any, ...] = ()
    def __init__(self, x: float, y: float, radius: float = SHOT_RADIUS):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt