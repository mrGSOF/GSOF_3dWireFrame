"""
 * Graphic Abstraction Layer (GAL) for PyGame
 * Created on: 30 Dec 2026
 * Author: Guy Soffer
 * Copyright (C) 2026 Guy Soffer
"""

import pygame

class Gal():
    WHITE     = (255,255,255)
    BLACK     = (0,0,0)
    RED       = (255,0,0)
    GREEN     = (0,170,0)
    BLUE      = (0,0,255)
    DARK_BLUE = (220,220,255)
    YELLOW    = (125,125,0)
    GRAY      = (50,50,50)

    def __init__(self, resX, resY, color=WHITE, title="New",):
        pygame.init()
        self.background = color
        self.screen = pygame.display.set_mode( (resX, resY) )
        self.clock = pygame.time.Clock()
        self.clearScreen()
        pygame.display.set_caption(title)

    def getWidth(self):
        return self.screen.get_width()

    def getHeight(self):
        return self.screen.get_height()
                    
    def clearScreen(self, color=None) -> None:
        color = self.background if color==None else color
        self.screen.fill(color)

    def drawLine(self, color, p1, p2):
        pygame.draw.line(self.screen, color, p1, p2)

    def refreshDisplay(self, fps=0):
        pygame.display.flip()
        if fps != 0:
            self.wait(fps)
        
    def wait(self, fps):
        self.clock.tick(fps)

    def quit(self):
        pygame.quit()
