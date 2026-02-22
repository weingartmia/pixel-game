import pygame


# Initialize Pygame
pygame.init()

# Set up the game window
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Hello Pygame")
timer = pygame.time.Clock()

on_box= pygame.USEREVENT + 1
color_change = pygame.USEREVENT +2

box = pygame.Rect((225, 225, 50, 50))
grow = True
color=True
red = (255,0,0)

pygame.time.set_timer(color_change,500)
image=pygame.image.load("player.PNG").convert_alpha()
# Game loop
running = True
while running:
    for event in pygame.event.get():

        if event.type ==on_box:
            print("called")
            print(box.width)
            if grow:

                box.inflate_ip(3, 3)
                grow = box.width < 75
                # grow=False
            else:
                box.inflate_ip(-3, -3)
                grow = box.width < 50
                # grow=True
        if event.type == color_change:
            print(color)
            if color:
                screen.fill(red)
                
            else:
                screen.fill((20,12,68))
            color = not color
        if event.type == pygame.QUIT:
            running = False

    if box.collidepoint(pygame.mouse.get_pos()):
        pygame.event.post(pygame.event.Event(on_box))


    # pygame.draw.rect(screen, red, box)
    screen.blit(image,box)
    pygame.display.update()
    timer.tick(30)
# Quit Pygame
pygame.quit()