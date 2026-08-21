#circle

import pygame
pygame.init()

screen = pygame.display.set_mode((500,500))
screen.fill((140,140,140))

pygame.draw.circle(screen,(0,200,140),(250,250),100)
pygame.draw.circle(screen,(0,0,255),(250,250),100,3)

pygame.display.update()

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

pygame.quit()