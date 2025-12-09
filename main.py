import sys
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from logger import log_state, log_event


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Player is the name of the class, not an instance of it
    # This must be done before any Player objects are created
    AsteroidField.containers = updatable
    Player.containers = (updatable, drawable)
    Shot.containers = (updatable, drawable, shots)
    Asteroid.containers = (updatable, drawable, asteroids)

    asteroid_field = AsteroidField()

    player_x = SCREEN_WIDTH / 2
    player_y = SCREEN_HEIGHT / 2
    player_1 = Player(player_x, player_y)

    running = True
    while running:
        log_state()

        screen.fill("black")
        updatable.update(dt)

        for each_asteroid in asteroids:
            if player_1.collides_with(each_asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            else:
                for each_shot in shots:
                    if each_asteroid.collides_with(each_shot):
                        log_event("asteroid_shot")
                        # each_asteroid.kill()
                        each_asteroid.split()

        for draw_obj in drawable:
            draw_obj.draw(screen)
        # print(dt)

        pygame.display.flip()
        dt = game_clock.tick(60)
        dt = dt / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            # elif event.type == pygame.KEYDOWN or event.type == pygame.KEYUP:
            #     if event.mod == pygame.KMOD_NONE:
            #         print('No modifier keys were in a pressed state when this '
            #               'event occurred.')
            #     else:
            #         if event.mod & pygame.KMOD_LSHIFT:
            #             print('Left shift was in a pressed state when this event '
            #                   'occurred.')
            #         if event.mod & pygame.KMOD_RSHIFT:
            #             print('Right shift was in a pressed state when this event '
            #                   'occurred.')
            #         if event.mod & pygame.KMOD_SHIFT:
            #             print('Left shift or right shift or both were in a '
            #                       'pressed state when this event occurred.')


if __name__ == "__main__":
    main()
