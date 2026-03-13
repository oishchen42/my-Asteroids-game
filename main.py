import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    for event in pygame.event.get():
        pass
    screen.fill("black")



if __name__ == "__main__":
    main()
