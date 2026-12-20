import pygame
from sys import exit

pygame.init()
screen = pygame.display.set_mode((800, 400))
pygame.display.set_caption('Game')
clock = pygame.time.Clock()
test_font = pygame.font.Font('runner game/font/Pixeltype.ttf', 50)

sky_surface = pygame.image.load('runner game/graphics/Sky.png')
ground_surface = pygame.image.load('runner game/graphics/ground.png')
text_surface = test_font.render('Hello World', False, "#000000")

while True:
    # check for inputs (event loop)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    # screen.blit(test_surface, (0,0))
    screen.blit(sky_surface, (0, 0))
    screen.blit(ground_surface, (0, 300))
    screen.blit(text_surface, (300, 50))

    # draw elements
    # update everything
    pygame.display.update()
    clock.tick(60)