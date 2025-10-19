from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        return super().draw(pygame.draw.circle(screen, "white", (self.position.x, self.position.y), self.radius, 2))
    
    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        split_angle = random.uniform(20, 50)

        split_asteroid_1_velocity = self.velocity.rotate(split_angle)
        split_asteroid_2_velocity = self.velocity.rotate(-split_angle)

        new_radius = self.radius - ASTEROID_MIN_RADIUS

        split_asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        split_asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
        split_asteroid_1.velocity = split_asteroid_1_velocity * 1.2
        split_asteroid_2.velocity = split_asteroid_2_velocity * 1.2