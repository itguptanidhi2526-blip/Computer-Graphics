import pygame

pygame.init()

screen = pygame.display.set_mode((600, 600))

pygame.display.set_caption("My first game")

x = 250
y = 150

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x -=1

    if keys[pygame.K_RIGHT]:
        x +=1

    if keys[pygame.K_UP]:
        y -=1

    if keys[pygame.K_DOWN]:
        y +=1

    screen.fill((255,255,255))

    pygame.draw.rect(screen, (0,0,255), (x,y,60,60))

    pygame.display.flip()

pygame.quit()
