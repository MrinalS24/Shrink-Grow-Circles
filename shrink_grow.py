import pygame

pygame.init()


WIDTH = 800
HEIGHT = 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))

class Circle():
    def __init__(self, radius, color, x, y):
        self.radius = radius
        self.__surface = screen
        self.color = color
        self.x = x
        self.y  = y
    
    def display(self):
        self.draw_circ = pygame.draw.circle(self.__surface, self.color, (int(self.x), int(self.y)), self.radius)
    

pradius = 100
yradius = 50
bradius = 75
oradius = 80
rradius = 30

pink_circ = Circle (pradius, (255, 192, 203), 400, 400)

yellow_circ = Circle(yradius, (255, 255, 0), 200, 100 )

blue_circ = Circle(bradius, (0,0,255), 600, 650)

orange_circ = Circle(oradius, (255, 165, 0), 100, 750)

red_circ = Circle(rradius, (255, 0, 0), 675, 250)



growing  = False


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit(0)
        if event.type == pygame.MOUSEBUTTONDOWN:
            growing = True
        
        elif event.type == pygame.MOUSEBUTTONUP:
            growing = False
        

    if growing:
        pradius += 0.1
        pink_circ = Circle(pradius, (255, 192, 203), 400, 400)
        yradius -= 0.1
        yellow_circ = Circle(yradius -40, (255, 255, 0), 200, 100)
        bradius += 0.1
        blue_circ = Circle(bradius, (0,0,255), 600, 650)
        oradius -= 0.1
        orange_circ = Circle(oradius, (255, 165, 0), 100, 500)
        rradius += 0.1
        red_circ = Circle(rradius, (255, 0, 0), 675, 250)

    
    if growing == False:
        pradius -= 0.1
        pink_circ = Circle(pradius, (255, 192, 203), 400, 400)
        yradius += 0.1
        yellow_circ = Circle(yradius, (255, 255, 0), 200, 100)
        bradius -= 0.1
        blue_circ = Circle(bradius, (0,0,255), 600, 650)
        oradius += 0.1
        orange_circ = Circle(oradius, (255, 165, 0), 100, 500)
        rradius -= 0.1
        red_circ = Circle(rradius, (255, 0, 0), 675, 250)



    screen.fill((0,0,0))
    pink_circ.display()
    yellow_circ.display()
    orange_circ.display()
    blue_circ.display()
    red_circ.display()
    pygame.display.update()





