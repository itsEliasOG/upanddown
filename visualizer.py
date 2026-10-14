import pygame 
import numpy as np
pygame.init()

play = True
fenster = pygame.display.set_mode((800, 600))

while play == True:
    aktion = pygame.event.get()
    if aktion != []:
        print(aktion)
    




#if fenster == True:
 #       pygame.display.set_mode((800, 600))



def Balken(farbe,x,y,höhe,breite):
    return farbe,x,y,höhe,breite


farbe = Balken(80,0,0,0,0)
x = Balken(0,0,0,0,0)
y = Balken(0,0,300,0,0)
höhe = Balken(0,0,0,150,0)
breite = Balken(0,0,0,0,4)


print ([1,2,3]* 2) 

nons = np.array([1,2,3])* 2 

print(nons)