import pygame #visualisierung 
import numpy as np #numpy fürs rechnen der ganzen Frequenzen (10000+)
pygame.init()

#Fenster bauen 
play = True
fenster = pygame.display.set_mode((800, 600))

def Balken(farbe,x,y,höhe,breite):
    return farbe,x,y,höhe,breite


farbe = Balken(80,0,0,0,0)
x = Balken(0,0,0,0,0)
y = Balken(0,0,300,0,0)
höhe = Balken(0,0,0,150,0)
breite = Balken(0,0,0,0,4)



while play == True:

    aktion = pygame.event.get()
    for Aktion in aktion:
        if Aktion.type == pygame.QUIT:
            play = False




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

pygame.quit()