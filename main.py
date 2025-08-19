import pygame
import sys
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Groups
    updateable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Assign classes to groups
    Player.containers = (updateable, drawable)
    Asteroid.containers = (asteroids, updateable, drawable)
    AsteroidField.containers = (updateable)
    Shot.containers = (shots, updateable, drawable)
    
    # Game objects
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    # Time
    clock = pygame.time.Clock()
    dt = 0

    while True:
        # Check for exit condition
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")

        # Update all classes in updateable
        updateable.update(dt)

        # Draw all objects in drawable
        for object in drawable:
            object.draw(screen)

        # Check for asteroid and player collision
        for asteroid in asteroids:
            if asteroid.is_collision(player):
                print("Game Over!")
                sys.exit()
            
            for shot in shots:
                if shot.is_collision(asteroid):
                    asteroid.split()
                    shot.kill()

        pygame.display.flip()
        dt = clock.tick(SCREEN_FRAMERATE) / 1000 

if __name__ == "__main__":
    main()
