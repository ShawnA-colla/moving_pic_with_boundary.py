import pygame
scr_w=800
scr_h=600
pygame.init()
screen = pygame.display.set_mode((scr_w,scr_h))

image = pygame.image.load(r'pygame\batman.jpeg')
x = 400
y = 300
x_change = 0
y_change = 0

blue = (0, 0, 255)
red = (255, 0, 0)
green = (0, 255, 0)
olo = (0, 255, 255)
purple = (255, 0, 255)
pink = (255, 0, 150)
yellow = (255, 255, 0)
speed = 10
running = True
img_w = 150
img_h = 190
image = pygame.transform.scale(image, (img_w, img_h))
clock = pygame.time.Clock()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    clock.tick(30)

    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_LEFT:
            x_change = -speed
            y_change = 0
        if event.key == pygame.K_RIGHT:
            x_change = speed
            y_change = 0
        if event.key == pygame.K_UP:
            y_change = -speed
            x_change = 0
        if event.key == pygame.K_DOWN:
            y_change = speed
            x_change = 0
    x = x + x_change
    y = y + y_change
    if x < 0:
        x= 0
    if y < 0:
        y = 0
    if x+img_w>scr_w:
        x=scr_w-img_w
    if y+img_h>scr_h:
        y=scr_h-img_h

    screen.fill((olo))
    screen.blit(image, (x, y))
    pygame.display.update()

pygame.quit()

