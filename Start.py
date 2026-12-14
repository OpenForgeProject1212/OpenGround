import pygame

pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()

x, y = 300, 200
vx, vy = 4, 3

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    x += vx
    y += vy
    if x < 10 or x > 590:
        vx = -vx
    if y < 10 or y > 390:
        vy = -vy

    screen.fill((20, 20, 30))
    pygame.draw.circle(screen, (255, 255, 255), (x, y), 10)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
