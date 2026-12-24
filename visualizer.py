import pygame #visualisierung 
import numpy as np #numpy fürs rechnen der ganzen Frequenzen (10000+)
pygame.init()#pygame MODUL init ist die FUNKTION 

#Fenster bauen 
play = True #True False sind Boolean
fenster = pygame.display.set_mode((1280, 720))#Max Macbook (1470 x 956 - Menüleiste Retina )
bz = True #gezeichneter Balken



#Bauplan für den Balken
höhe_array = [200, 250, 300, 350, 400, 450, 500]

lila = (150, 0, 255) #Farbe ist ein Tuple der aus mehreren Zahlen zusammengefügt wird mit ()
magenta= (255, 0, 255)
gelb = (255, 255, 0)
breite = 100

x = 0
richtung = True
multi = 1 # Gibt die Anzahl der Schritte an, 1x n, 2x = dopelt 3x = dreifach usw.

      
#(0, 0) ist oben links, y zählt nach unten. y ist die obere Kante vom Balken.
#Fensterhöhe (720) minus Balkenhöhe = Balken steht genau unten auf dem Boden.




#Meine aktive Schleife (live das was man sehen soll)
print("vor der Game-Loop")
while play == True:

    for i in range(0,6):        
        #print (höhe_array[i])
        y = 720 - höhe_array[i]
        pygame.draw.rect(fenster, lila, (i * 150, y, breite, höhe_array[i]))

        if i >= 1:                 
            x = x + 100

            
        if richtung == True: #Hier kommt höhe = 200 an
            if y != 0 or y < 0:

  
                höhe_array[i] = höhe_array[i] + multi #wachsen des lilanen Balkens


        if höhe_array[i] >= 1280:
            richtung = False


        elif richtung == False:
            print("FINALE HÖHE")
            
                
                    

    pygame.display.flip()
    fenster.fill((0,0,0)) #Nach jedem gezeichneten Balken das Fenster übermalen

            


    #if höhe_array >= 1280:
    #    richtung = False


#    elif richtung == False:
#       print(höhe, "Final")
    

    
    
    
    aktion = pygame.event.get()
    for Aktion in aktion:
        if Aktion.type == pygame.QUIT:
            play = False
            








#Abfragen nachdem die Schleife mit play = False beendet wurde
print ([1,2,3]* 2)

nons = np.array([1,2,3])* 2 

print(nons)

pygame.quit()#sowas wie Ctrl+C 
