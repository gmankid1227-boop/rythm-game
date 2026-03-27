import pygame
import time

#initializes pygame and display
pygame.init()
screen = pygame.display.set_mode((700, 700))
pygame.display.set_caption("window")



#initializes pygame clock and deltatime
clock = pygame.time.Clock()
dt=0

running = True

start_music = pygame.USEREVENT + 1
pygame.time.set_timer(start_music, 1000, 1)

#initializes player_pos as a 2d vector
player_pos = pygame.Vector2(screen.get_height()/2, screen.get_width()/-17)




pygame.mixer.music.load("D_N_A _ 25時、ナイトコードで。 × 鏡音リン.mp3")
#main loop
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == start_music:
            pygame.mixer.music.play(0, 0.0, 0)
    screen.fill("black")

    #draws a circle on the screen using a surface, color, centerpoint, and radius
    pygame.draw.circle(screen, "blue", player_pos, 40)

    #checks for key inputs
    keys = pygame.key.get_pressed()
    if running:
        player_pos.y +=500*dt

    #if key_uparrow is pressed while player_pos.y is greater than screen.get_height-(insertvalue) but lower than screen.get_height, allow the program to print "PERFECT"
    if keys[pygame.K_UP] and player_pos.y >= screen.get_height()-100 and player_pos.y <= screen.get_height(): 
        print("PERFECT!")
        
    pygame.display.flip()

    #updates deltatime
    dt=clock.tick(60)/1000

    """ if music_playing != True:
        pygame.time.delay(2000)
        pygame.mixer.music.play(0, 0.0, 0)
        music_playing = True"""