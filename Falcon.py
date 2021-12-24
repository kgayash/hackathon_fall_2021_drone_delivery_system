## Krrish Gayash
## 8 years old
## Theme of project - "Trade, Commerce and the Future"
## Name of project - "Falcon Drone Delivery System"
import pygame_menu 
import random
import pygame
from pygame.locals import *
import math
pygame.init()
total_cost=0
screen=pygame.display.set_mode((750,750))
def game(city):
    unit_cost=2    #2$ per mile
    color_mv=(255,255,255)
    color_pa=(255,255,255)
    color_pl=(255,255,255)
    color_sfo=(255,255,255)
    color_fm=(255,255,255)
    color_sj=(255,255,255)
    SV={"MV":4,"PA":11,"PL":35,"SFO":29,"FM":20,"SJ":11}
    total_cost=unit_cost*SV[city]
    if city=="MV":
        color_mv=(0,255,0)
    if city=="PA":
        color_pa=(0,255,0)
    if city=="PL":
        color_pl=(0,255,0)
    if city=="SFO":
        color_sfo=(0,255,0)
    if city=="FM":
        color_fm=(0,255,0)
    if city=="SJ":
        color_sj=(0,255,0)
        
    screen=pygame.display.set_mode((750,750))
    pygame.display.set_caption("Falcon Drone Delivery System")
    clock=pygame.time.Clock()
    while True:

        screen.fill((30,50,200))
        text("DELIVERY COST",400,25,(0,0,0),40)
        text("$"+str(total_cost),400,80,(0,0,0),40)
        
        
        text("SV",315,300,(255,0,0),25)

        #Mountain view
        pygame.draw.line(screen,(0,0,0),(315,300),(225,225),3)
        text("MV",220,197,color_mv,25)

        #Palo Alto
        pygame.draw.line(screen,(0,0,0),(315,300),(300,150),3)
        text("PA",320,130,color_pa,25)
        
        #Pleasanton
        pygame.draw.line(screen,(0,0,0),(315,300),(659,169),3)
        text("PL",679,149,color_pl,25)

        #San Francisco
        pygame.draw.line(screen,(0,0,0),(315,300),(640,300),3)
        text("SFO",660,280,color_sfo,25)

        #Fremont
        pygame.draw.line(screen,(0,0,0),(315,300),(550,680),3)
        text("FM",570,660,color_fm,25)

        #San Jose
        pygame.draw.line(screen,(0,0,0),(315,300),(225,500),3)
        text("SJ",200,480,color_sj,25)


        for event in pygame.event.get():
             if event.type==KEYDOWN:
                #pygame.quit()
                return
                
        pygame.display.update()

def text(msg,x,y,color,size):                           #generic funtcion for displaying text on screen  
    fontobj=pygame.font.SysFont("freesans",size)        #font is a class,SysFont and render are methods
    msgobj=fontobj.render(msg,False,color)
    screen.blit(msgobj,(x,y))

menu = pygame_menu.Menu('Falcon Drone Delivery System', 600, 200,
                       theme=pygame_menu.themes.THEME_BLUE)
menu.add.text_input('City:', default="SV", onreturn=game)
menu.add.button('Quit', pygame_menu.events.EXIT)
menu.mainloop(screen)



