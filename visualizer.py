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
höhe = 200
x = 0
xn = x + 300
y = 720 - höhe
yn = y
richtung = True
multi = 1 # Gibt die Anzahl der Schritte an, 1x n, 2x = dopelt 3x = dreifach usw.
multin = 2
höhen = höhe #also 1:1 Höhe unter anderem Namen
#abstand = X von Balken i +300
      
#(0, 0) ist oben links, y zählt nach unten. y ist die obere Kante vom Balken.
#Fensterhöhe (720) minus Balkenhöhe = Balken steht genau unten auf dem Boden.




#Meine aktive Schleife (live das was man sehen soll)
print(höhe, "vor der Game-Loop")
while play == True:

    for i in range(0,1):
        BLOCK = pygame.draw.rect(fenster, lila, (x, y, breite, höhe_array[1]))
        pygame.draw.rect(fenster, gelb, (xn, yn, breite, höhe_array[2]))
        print (BLOCK)

        pygame.display.flip()
        if richtung == True: #Hier kommt höhe = 200 an
            if y != 0 or y < 0:

  
                höhe = höhe + multi #wachsen des lilanen Balkens
                höhen = höhen + multin #wachsen des gelben Balkens

                #ALL DAS + 3 Zeilen für gleichbleiben des Bodens
                y = y - multi
                yn = yn - multin

                #print(yn, "Y", höhe, "HÖHE ")
                #if y == 0:
                #    print("LIMIT+y", yn, "yn")
                #if yn == 0:
                #    print("LIMIT+yn")
                    
                pygame.draw.rect(fenster, lila, (x, y, breite, höhe))
                pygame.draw.rect(fenster, gelb, (xn , yn, breite, höhe))
                
                
                pygame.display.flip()
                fenster.fill((0,0,0)) 
            

        pygame.draw.rect(fenster, lila, (x, y, breite, höhe))
        pygame.draw.rect(fenster, gelb, (xn , yn, breite, höhe))

        pygame.display.flip()
        fenster.fill((0,0,0)) #Nach jedem gezeichneten Balken das Fenster übermalen

            
        #print(höhe)


        if höhe >= 1280:
            richtung = False


        elif richtung == False:
            print(höhe, "Final")
    

    
    
    
    aktion = pygame.event.get()
    for Aktion in aktion:
        if Aktion.type == pygame.QUIT:
            play = False
            








#Abfragen nachdem die Schleife mit play = False beendet wurde
print ([1,2,3]* 2)

nons = np.array([1,2,3])* 2 

print(nons)

pygame.quit()#sowas wie Ctrl+C 
