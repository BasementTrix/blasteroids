import random
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        print(f"New astroid at {x},{y} @ {radius}")
        super().__init__(x, y, radius)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
        new_angle =  random.uniform(20, 50)
        unit_vector = pygame.Vector2(0,1)
        asteroid_1_vector = self.velocity.rotate(new_angle)
        asteroid_2_vector = self.velocity.rotate(-new_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        print(f"calling Asteroid({self.position}, {new_radius})")
        asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_1.velocity += asteroid_1_vector * 1.2
        asteroid_2.velocity += asteroid_2_vector



    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
