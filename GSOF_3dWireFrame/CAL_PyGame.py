"""
 * Control Abstraction Layer (CAL) for PyGame
 * Created on: 30 Dec 2026
 * Author: Guy Soffer
 * Copyright (C) 2026 Guy Soffer
"""

import os, pygame

os.environ["SDL_JOYSTICK_ALLOW_BACKGROUND_EVENTS"] = "1"

class Cal():
    def __init__(self):
        pygame.init()
        self.joysticks = []
        self.joyId = None
        self.joystickInit()
        for found in self.getJoysticks():
            print(found)
        
        for member in dir(pygame):
            if "K_" in member:
                val = getattr(pygame, member)
                #print("%s = %d"%(member, val))
                setattr(self, member, val)

    def joystickInit(self) -> list:
        pygame.joystick.init()
        self.joysticks = [pygame.joystick.Joystick(x) for x in range(pygame.joystick.get_count())]
        return self.getJoysticks()

    def selectJoystick(self, joyId=0) -> list:
        self.joyId = joyId

    def getJoystickDesc(self, joyId=None, joy=None) -> list:
        if (joyId == None) and (joy == None) and (self.joyId != None):
            joy = self.joysticks[self.joyId]
        elif (joyId != None):
            joy = self.joysticks[joyId]
        if (joy != None):
            return "%s - GUID:%s"%(joy.get_name(), joy.get_guid())
        return ""

    def getJoysticks(self) -> list:
        joys = []
        for i,joy in enumerate(self.joysticks):
            joys.append("%d. %s"%(i, self.getJoystickDesc(joy=joy)))
        return joys

    def _getVals(self, get_attr, n_attr) -> list:
        if self.joyId == None:
            return []
        joy = self.joysticks[self.joyId]
        n = getattr(joy, n_attr)()
        vals =[0]*n
        get = getattr(joy, get_attr)
        for i in range(0,n):
            vals[i] = get(i)
        return vals
        
    def getJoyAxis(self) -> list:
        return self._getVals("get_axis", "get_numaxes")

    def getJoyButtons(self) -> list:
        return self._getVals("get_button", "get_numbuttons")

    def getJoyHatsXY(self) -> list:
        return self._getVals("get_hat", "get_numhats")
        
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

    joyConnected = False
    if len(cal.joysticks) > 0:
        joyConnected = True
        cal.selectJoystick(0)
    run = True
    mPosZ = 0
    while run:

        mPosX, mPosY = cal.getMousePosXY()
        keys = pygame.key.get_pressed()
        mPosZ += (keys[cal.K_z] -keys[cal.K_x])*2
        print("mPosX=%d, mPosY=%d, mPosZ=%d"%(mPosX, mPosY, mPosZ))
        if joyConnected == True:
            print("Axis:", cal.getJoyAxis())
            print("HAT:", cal.getJoyHatsXY())
            print("Buttons:", cal.getJoyButtons())

        if cal.isEventQuit():
            print("QUIT event detected!")
            run = False
        pygame.display.flip()
        clock.tick(2)
