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
        self.keys = Cal_keys()
        self.mouse = Cal_mouse()
        self.joystick = Cal_joystick()

    def isEventQuit(self) -> bool:
        self.events = pygame.event.get()
        for event in self.events:
            if event.type == pygame.QUIT:
              return True
            if event.type == pygame.MOUSEWHEEL:
              self.mouse._wheelEvent(event.x, event.y)
        return False

class Cal_keys():
    def __init__(self):
        for member in dir(pygame):
            if "K_" in member:
                val = getattr(pygame, member)
                #print("%s = %d"%(member, val))
                setattr(self, member, val)

    def getPressed(self) -> tuple:
        return pygame.key.get_pressed()

class Cal_mouse():
    def __init__(self, wheelFactor=10):
        self.wheelFactor = wheelFactor
        self.wheelX = 0
        self.wheelY = 0
        
    def getPosXY(self) -> tuple:
        return pygame.mouse.get_pos()

    def getButtonsLMR(self) -> list:
        return pygame.mouse.get_pressed()

    def getWheelXY(self) -> tuple:
        return (self.wheelX, self.wheelY)

    def _wheelEvent(self, sizeX, sizeY):
        # event.y > 0 means scrolling up; event.y < 0 means scrolling down
        self.wheelX += sizeX * self.wheelFactor 
        self.wheelY += sizeY * self.wheelFactor 
    
class Cal_joystick():
    def __init__(self):
        joys = self.initJoystick()
        for joy in joys:
            print(joy)
        
    def initJoystick(self) -> list:
        pygame.joystick.init()
        self.joysticks = [pygame.joystick.Joystick(x) for x in range(pygame.joystick.get_count())]
        return self.getJoysticks()

    def select(self, joyId=0) -> list:
        self.joyId = joyId

    def getDesc(self, joyId=None, joy=None) -> list:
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
            joys.append("%d. %s"%(i, self.getDesc(joy=joy)))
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
        
    def getAxis(self) -> list:
        return self._getVals("get_axis", "get_numaxes")

    def getButtons(self) -> list:
        return self._getVals("get_button", "get_numbuttons")

    def getHatsXY(self) -> list:
        return self._getVals("get_hat", "get_numhats")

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
    if len(cal.joystick.joysticks) > 0:
        joyConnected = True
        cal.joystick.select(0)
    run = True
    mPosZ = 0
    while run:
        mPosX, mPosY = cal.mouse.getPosXY()
        mWhlX, mWhlY = cal.mouse.getWheelXY()
        mBtnL, mBtnM, mBtnR = cal.mouse.getButtonsLMR()
        keys = cal.keys.getPressed()
        mPosZ += keys[cal.keys.K_z] -keys[cal.keys.K_x]
        print("mPosX=%d, mPosY=%d, mPosZ=%d"%(mPosX, mPosY, mPosZ))
        print("mBtnL=%d, mBtnM=%d, mBtnR=%d"%(mBtnL, mBtnM, mBtnR))
        print("mWhlX=%d, mWhlY=%d"%(mWhlX, mWhlY))
        if joyConnected == True:
            print("Axis:", cal.joystick.getAxis())
            print("HAT:", cal.joystick.getHatsXY())
            print("Buttons:", cal.joystick.getButtons())

        if cal.isEventQuit():
            print("QUIT event detected!")
            run = False
        pygame.display.flip()
        clock.tick(2)
