from turtle import *
class Face:
    def __init__(self, xpos, ypos):
        self.size = 90
        self.coord ="small"
    def setSize(self, radious):
        self.size = radious
    def draw(self):
        self.goHome()
        pensize(3)
        speed(0)
        self.drawOutline()
        self.drawEye(135)
        self.drawMouthe(45)
        pensize(5)
    def goHome(self):
        penup()
        goto(self.coord)
        setheading(0)
    def drawOutline(self):
        penup()
    def drawEye(self, turn):
        penup()
        
        
               
        






