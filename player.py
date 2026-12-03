import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS
from shot import Shot
from typing import Any

class Player(CircleShape):
    containers: tuple[Any, ...] = ()
    def __init__(self, x: float, y: float, radius: int = PLAYER_RADIUS, shot_cooldown: float = 0):
        super().__init__(x, y, radius)
        self.rotation: float = 0
        self.shot_cooldown = shot_cooldown

    def triangle(self) -> list[pygame.Vector2]:
        forward: pygame.Vector2 = pygame.Vector2(0, 1).rotate(self.rotation)
        right: pygame.Vector2 = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)
    
    def rotate(self, dt: float):
        self.rotation += (PLAYER_TURN_SPEED * dt)

    def move(self, dt: float):
        player_vector = pygame.Vector2(0,1).rotate(self.rotation)
        player_vector *= PLAYER_SPEED * dt
        self.position += player_vector

    def shoot(self):
        if not (self.shot_cooldown > 0):
            self.shot_cooldown += PLAYER_SHOOT_COOLDOWN_SECONDS
            x, y = self.position
            shot = Shot(x, y)
            shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOT_SPEED

    def update(self, dt: float):
        self.shot_cooldown -= dt

        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
        