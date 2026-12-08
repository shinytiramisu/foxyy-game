import pygame

#Initializing pygame
pygame.init()

#Creating window dimensions for foxy
WIDTH = 800
HEIGHT = 600

#Creating a screen and adding colour
screen  = pygame.display.set_mode((WIDTH, HEIGHT))
forest_Color = pygame.Color(121,207,60)


#Setting title of game 
pygame.display.set_caption("Foxy - Survive the forest")

#Main game loop 

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

#adding colour to game
    screen.fill(forest_Color)

#Rendering the game 
    pygame.display.flip()

    
pygame.quit()
