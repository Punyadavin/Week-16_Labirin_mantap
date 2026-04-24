import pygame
import sys

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))

# posisi awal gambar
x = WIDTH // 2
y = HEIGHT // 2

x1 = WIDTH //2
y1 = HEIGHT//2
speed = 5  # kecepatan gerak
facing_right = True 

# HANDLE ERROR LOADING IMAGE
try:
    original_image = pygame.image.load('ayam.jpg')
    org_image = pygame.transform.scale(original_image, (190, 190))
except pygame.error as e:
    print(f"Error loading image : {e}")
    sys.exit()

try:
    original1_image = pygame.image.load('kambing.jpg')
    org1_image = pygame.transform.scale(original1_image, (160, 160))
except pygame.error as e:
    print(f"Error loading image : {e}")
    sys.exit()

running = True
clock = pygame.time.Clock()

while running:
    clock.tick(60)  # biar FPS stabil

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # ambil input keyboard
    keys = pygame.key.get_pressed()

    if keys[pygame.K_w]:
        y -= speed
    if keys[pygame.K_s]:
        y += speed
    if keys[pygame.K_a]:
        x -= speed
    if keys[pygame.K_d]:
        x += speed

    keys1 = pygame.key.get_pressed()

    if keys[pygame.K_i]:
        y1 -= speed
    if keys[pygame.K_k]:
        y1 += speed
    if keys[pygame.K_j]:
        x1 -= speed
    if keys[pygame.K_l]:
        x1 += speed

    #temporary image(biar bisa nengok kanan kiri)
    display_image = original_image 
    if not facing_right:
        display_image=pygame.transform.flip(original_image,True,False)

    # clear screen
    screen.fill((255, 255, 255))

    # gambar di posisi baru
    screen.blit(org_image, (x, y))
    screen.blit(org1_image, (x1,y1))

    pygame.display.flip()

pygame.quit()