import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FRAME_RATE
from logger import log_state

def main():
    VERSION = pygame.version.ver    
    print(f"Starting Asteroids with pygame version: {VERSION}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    while True:
        log_state()

        # check for user inputs
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        # update the game world

        # draw the game to the screen
        screen.fill("black")
        pygame.display.flip()

        dt = clock.tick(FRAME_RATE) / 1000

if __name__ == "__main__":
    main()
