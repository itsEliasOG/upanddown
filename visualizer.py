import pygame #visualisierung 
import numpy as np #numpy fürs rechnen der ganzen Frequenzen (10000+)
pygame.init()#pygame MODUL init ist die FUNKTION 

#Fenster bauen 
play = True #True False sind Boolean
fenster = pygame.display.set_mode((1280, 720))#Max Macbook (1470 x 956 - Menüleiste Retina )
bz = True #gezeichneter Balken


#alter Balken
#def Balken(farbe,x,y,höhe,breite):
#   return farbe,x,y,höhe,breite



#Bauplan für den Balken
farbe = (100, 0, 225) #Farbe ist ein Tuple der aus mehreren Zahlen zusammengefügt wird mit ()
breite = 100
höhe = 200
x = 0
y = 720 - höhe
richtung = True


while höhe > 0:
    if richtung == True:
        höhe = höhe + 0.01
        print("höhe", "DJ")
        if höhe >= 1280:
            richtung = False
    elif richtung == False:
        print(höhe, "Final")
        
        
#(0, 0) ist oben links, y zählt nach unten. y ist die obere Kante vom Balken.
#Fensterhöhe (720) minus Balkenhöhe = Balken steht genau unten auf dem Boden.




#Meine aktive Schleife (live das was man sehen soll)
print(höhe, "vor der Game-Loop")
while play == True:

    pygame.draw.rect(fenster, farbe, (x, y, breite, höhe))
    y = 720 - höhe
    for i in range(20):
        richtung
    #for ii in range(19):
        #richtung
    #print(y,höhe)
    pygame.display.flip()
    fenster.fill((0,0,0))
            #Nach jedem gezeichneten Balken das Fenster übermalen

    
    
    
    aktion = pygame.event.get()
    for Aktion in aktion:
        if Aktion.type == pygame.QUIT:
            play = False
            








#Abfragen nachdem die Schleife mit play = False beendet wurde
print ([1,2,3]* 2) 

nons = np.array([1,2,3])* 2 

print(nons)

pygame.quit()#sowas wie Ctrl+C