import pygame
from constants import (PLAYER_RADIUS,
                       LINE_WIDTH,
                       PLAYER_TURN_SPEED,
                       PLAYER_SPEED,
                       PLAYER_SHOOT_SPEED,
                       PLAYER_SHOOT_COOLDOWN_SECONDS,
                       SHOT_RADIUS)
from circleshape import CircleShape
from shot import Shot


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        player_triangle = self.triangle()
        pygame.draw.polygon(screen, "white", player_triangle, LINE_WIDTH)

    def shoot(self):
        if self.shot_cooldown > 0:
            return
        else:
            self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

        this_shot = Shot(self.position, SHOT_RADIUS)
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SHOOT_SPEED
        this_shot.velocity = rotated_with_speed_vector

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def update(self, dt):
        if self.shot_cooldown > 0:
            self.shot_cooldown -= dt
        elif self.shot_cooldown < 0:
            self.shot_cooldown = 0
            
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            motion = dt
            self.move(motion)

        if keys[pygame.K_a]:
            rotation = 0 - dt
            self.rotate(rotation)

        if keys[pygame.K_s]:
            motion = 0 - dt
            self.move(motion)

        if keys[pygame.K_d]:
            rotation = dt
            self.rotate(rotation)

        if keys[pygame.K_SPACE]:
            self.shoot()
