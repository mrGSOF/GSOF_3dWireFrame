"""
 * Graphic Abstraction Layer (GAL) for PyGame
 * Created on: 30 Dec 2026
 * Author: Guy Soffer
 * Copyright (C) 2026 Guy Soffer
"""

import pygame

from GSOF_3dWireFrame.GAL_base import Gal_base

class Gal(Gal_base):

    def __init__(self, resX, resY, color=Gal_base.WHITE, title="New"):
        super().__init__(resX, resY, color)
        pygame.init()
        self.screen = pygame.display.set_mode( (resX, resY) )
        self.clock = pygame.time.Clock()
        pygame.display.set_caption(title)
        self.clearScreen()

    def getWidth(self):
        return self.screen.get_width()

    def getHeight(self):
        return self.screen.get_height()
                    
    def clearScreen(self, color=None) -> None:
        self.screen.fill( super().clearScreen(color) )

    def drawLine(self, color, p1, p2):
        pygame.draw.line(self.screen, color, p1, p2)

    def refreshDisplay(self, fps=0, cls=True):
        pygame.display.flip()
        super().refreshDisplay(fps, cls)
        
    def wait(self, fps):
        self.clock.tick(fps)

    def quit(self):
        pygame.quit()
