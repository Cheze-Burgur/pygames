import pygame
from sys import exit

pygame.init()
screen = pygame.display.set_mode((800, 400))
pygame.display.set_caption('Game')
clock = pygame.time.Clock()
test_font = pygame.font.Font('runner game/font/Pixeltype.ttf', 50)

sky_surface = pygame.image.load('runner game/graphics/Sky.png').convert()
ground_surface = pygame.image.load('runner game/graphics/ground.png').convert()
text_surface = test_font.render('Hello World', False, "#000000")

snail_surface = pygame.image.load('runner game/graphics/snail/snail1.png').convert_alpha()
snail_x_pos = 600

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

    snail_x_pos -= 4
    if snail_x_pos < -72:
        snail_x_pos = 800
    screen.blit(snail_surface, (snail_x_pos, 250))

    # draw elements
    # update everything
    pygame.display.update()
    clock.tick(60)