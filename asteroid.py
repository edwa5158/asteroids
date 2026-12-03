import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MAX_RADIUS, ASTEROID_MIN_RADIUS
from logger import log_event
import random
from typing import Any

class Asteroid(CircleShape):
    containers: tuple[Any, ...] = ()
    def __init__(self, x: float, y: float, radius: float):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt: float):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        radius = self.radius - ASTEROID_MIN_RADIUS
        if radius <= 0:
            return
        else:
            log_event("asteroid_split")
            x , y = self.position
            angle: float = random.uniform(20, 50)
            first_velocity = self.velocity.rotate(angle) * 1.2
            second_velocity = self.velocity.rotate(-angle) * 1.2
            
            first_asteroid =  Asteroid(x, y, radius)
            first_asteroid.velocity = first_velocity

            second_asteroid = Asteroid(x, y, radius)            
            second_asteroid.velocity = second_velocity
