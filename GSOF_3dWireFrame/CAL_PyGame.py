"""
 * Control Abstraction Layer (CAL) for PyGame
 * Created on: 31 May 2026
 * Author: Guy Soffer
 * Copyright (C) 2026 Tzur Soffer
"""

import pygame


class Cal():

    def __init__(self):
        pygame.init()
        for member in dir(pygame):
            if "K_" in member:
                val = getattr(pygame, member)
                #print("%s = %d"%(member, val))
                setattr(self, member, val)

    def getMousePosXY(self) -> tuple:
        return pygame.mouse.get_pos()

    def getKeysPressed(self) -> tuple:
        return pygame.key.get_pressed()

    def isEventQuit(self) -> bool:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
              return True
        return False

if __name__ == "__main__":
    def initPyGame():
        global screen, clock
        screen = pygame.display.set_mode( (100, 100) )
        screen.fill((90,90,90))
        pygame.display.set_caption("CAL Test")
        clock = pygame.time.Clock()

    screen, clock = None, None
    initPyGame()
    cal = Cal()
    run = True
    mPosZ = 0
    while run:
        mPosX, mPosY = cal.getMousePosXY()
        keys = pygame.key.get_pressed()
        mPosZ += (keys[cal.K_z] -keys[cal.K_x])*2
        print("mPosX=%d, mPosY=%d, mPosZ=%d"%(mPosX, mPosY, mPosZ))

        if cal.isEventQuit():
            print("QUIT event detected!")
            run = False
        pygame.display.flip()
        clock.tick(10)
