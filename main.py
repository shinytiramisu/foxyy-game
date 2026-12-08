import pygame

#initialize pygame 

pygame.init()

#window dimensions

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH,HEIGHT))
screen.fill((34,123,40))

#Set window title 

pygame.display.set_caption("FOXY")

#Main game loop

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()