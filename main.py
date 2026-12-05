import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()

    Shot.containers = (shots, drawable, updatable)

    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    dt = 0.0
    score = 0
    size_labels = {60: "Large", 40: "Medium", 20: "Small"}
    size_counts = {"Large": 0, "Medium": 0, "Small": 0}

    while True:
        log_state()

        score_font = pygame.font.Font(None, 36)
        individual_font = pygame.font.Font(None, 20)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)

        for sprite in asteroids:
            for shot in shots:
                if sprite.collides_with(shot):
                    log_event("asteroid_shot")
                    score += sprite.radius//20
                    size_label = size_labels.get(sprite.radius, "Unknown")
                    size_counts[size_label] += 1
                    sprite.split()
                    shot.kill()
            
            if sprite.collides_with(player):
                log_event("player_hit")
                print(f"Score: {score}")
                for size, count in size_counts.items():
                    print(f"{size}: {count}")
                print('Game over!')
                sys.exit()

        screen.fill("black")

        score_text = score_font.render(f'Score: {score}', True, (255, 255, 255))
        large_text = individual_font.render(f'Large: {size_counts["Large"]}', True, (255, 255, 255))
        medium_text = individual_font.render(f'Medium: {size_counts["Medium"]}', True, (255, 255, 255))
        small_text = individual_font.render(f'Small: {size_counts["Small"]}', True, (255, 255, 255))

        screen.blit(score_text, (10, 10))
        screen.blit(large_text, (10, 35))
        screen.blit(medium_text, (10, 50))
        screen.blit(small_text, (10, 65))

        for sprite in drawable:
            sprite.draw(screen)
        
        pygame.display.flip()

        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
