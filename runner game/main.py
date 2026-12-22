import pygame
from sys import exit

pygame.init()
screen = pygame.display.set_mode((800, 400))
pygame.display.set_caption('Game')
clock = pygame.time.Clock()
test_font = pygame.font.Font('runner game/font/Pixeltype.ttf', 50)

sky_surf = pygame.image.load('runner game/graphics/Sky.png').convert()
ground_surf = pygame.image.load('runner game/graphics/ground.png').convert()

score_surf = test_font.render('Score: 0', False, "#000000")
score_rect = score_surf.get_rect(midtop = (400, 50))

snail_surf = pygame.image.load('runner game/graphics/snail/snail1.png').convert_alpha()
snail_rect = snail_surf.get_rect(midbottom = (600, 300))

player_surf = pygame.image.load('runner game/graphics/player/player_walk_1.png').convert_alpha()
player_rect = player_surf.get_rect(midbottom = (80, 300))

while True:
    # check for inputs (event loop)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    # draw elements
    screen.blit(sky_surf, (0, 0))
    screen.blit(ground_surf, (0, 300))
    pygame.draw.rect(screen, "#ffbbbb", score_rect)
    pygame.draw.rect(screen, "#FF0000", score_rect, 10)
    screen.blit(score_surf, score_rect)

    snail_rect.x -= 4
    if snail_rect.right <= 0: snail_rect.left = 800
    screen.blit(snail_surf, snail_rect)
    screen.blit(player_surf, player_rect)

    pygame.draw.line(screen, 'black', pygame.mouse.get_pos(), snail_rect.center, 10)
    pygame.draw.ellipse(screen, 'Blue', pygame.Rect(50, 200, 100, 100))

    # update everything
    pygame.display.update()
    clock.tick(60)