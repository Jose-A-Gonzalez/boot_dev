import pygame
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, LINE_WIDTH
from logger import log_state, log_event 
import sys
def main():
    pygame.init()
    shots = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Shot.containers = (shots,drawable,updatable)
    Player.containers = (updatable,drawable)
    Asteroid.containers = (asteroids,updatable, drawable)
    AsteroidField.containers = (updatable)
    asteroidfied = AsteroidField()
    x, y = SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2
    player_instance = Player(x, y) 
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    
    while True:
        log_state()
        screen.fill("black")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        for group in drawable:
            group.draw(screen)
        #player_instance.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000  # Limit to 60 FPS and get delta time in seconds
        #player_instance.update(dt)
        updatable.update(dt)
        for g in asteroids:
            if g.collides_with(player_instance):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            for s in shots:
                if g.collides_with(s):
                    log_event("asteroid_shot")
                    g.split()
                    s.kill()
        

if __name__ == "__main__":
    main()
