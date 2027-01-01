"""
 * Graphic Abstraction Layer (GAL) API
 * Created on: 30 Dec 2026
 * Author: Guy Soffer
 * Copyright (C) 2026 Guy Soffer
"""

class Gal_base():
    WHITE     = (255,255,255)
    BLACK     = (0,0,0)
    RED       = (255,0,0)
    GREEN     = (0,170,0)
    BLUE      = (0,0,255)
    DARK_BLUE = (220,220,255)
    YELLOW    = (125,125,0)
    GRAY      = (50,50,50)

    def __init__(self, resX, resY, color=WHITE):
        self.screenSize = (resX, resY)
        self.background = color

    def getWidth(self):
        return self.screenSize[0]

    def getHeight(self):
        return self.screenSize[1]
                    
    def clearScreen(self, color=None) -> None:
        return self.background if color==None else color

    def drawLine(self, color, p1, p2):
        return

    def refreshDisplay(self, fps=0, cls=True):
        if cls == True:
            self.clearScreen()
        if fps != 0:
            self.wait(fps)
        
    def wait(self, fps):
        return

    def quit(self):
        return
