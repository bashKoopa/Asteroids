import pygame
import sys
from shot import Shot
from circleshape import CircleShape
from asteroidfield import AsteroidField
from asteroid import Asteroid
from logger import log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state
from player import Player

def main():
	pygame.init()
	print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	print(f"Screen width: {SCREEN_WIDTH}")
	print(f"Screen height: {SCREEN_HEIGHT}")
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	clock = pygame.time.Clock()
	dt = 0.0
	lives = 5
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()
	Shot.containers = (shots, updatable, drawable)
	Player.containers = (updatable, drawable)
	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = (updatable)
	asteroid_field = AsteroidField()
	player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, PLAYER_RADIUS)
	while True:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		screen.fill("black")
		for sprite in drawable:
			sprite.draw(screen)
		updatable.update(dt)
		for sprite in asteroids:
			if player.collides_with(sprite) == True:
				player.kill()
				lives -= 1
				log_event("player_hit")
				if lives == 0:
					print("Game over!")
					sys.exit()
				else:
					player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, PLAYER_RADIUS)
		for sprite in asteroids:
			for sprite2 in shots:
				if sprite2.collides_with(sprite):
					log_event("asteroid_shot")
					sprite.split()
					pygame.sprite.Sprite.kill(sprite2)
		pygame.display.flip()
		dt = clock.tick(60) / 1000

if __name__ == "__main__":
	main()
