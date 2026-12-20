import pygame
from sys import exit

pygame.init()
screen = pygame.display.set_mode((800, 400))
pygame.display.set_caption('Game')

clock = pygame.time.Clock()

test_surface = pygame.Surface((100,200))
test_surface.fill('#ff0000')

while True:
    # check for inputs (event loop)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    # screen.blit(test_surface, (0,0))
    screen.blit(test_surface, (200, 100))

    # draw elements
    # update everything
    pygame.display.update()
    clock.tick(60)