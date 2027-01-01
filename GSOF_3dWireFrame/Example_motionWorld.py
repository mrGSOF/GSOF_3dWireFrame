import math
from Lib3D.Object_WireFrame import Object_wireFrame as Object
from Lib3D.Assembly import Assembly
from Lib3D import Objects
from Lib3D import WireFrame_display as DISP
from modules import Controls
from GAL_PyGame import Gal
from CAL_PyGame import Cal

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

if __name__ == "__main__":
    gal = Gal(SCREEN_WIDTH, SCREEN_HEIGHT, Gal.WHITE, "3D Wire Frame Shapes")
    cal = Cal()

    world = Assembly(objects = (
        Object(filename="./objects/house.json", color=(0,180,180), name="HOUSE"),
        Object(Objects.net(20,20), color=(0,100,0), name="GROUND").scale(0.005)\
        .rotate(x=math.pi/2, y=0, z=0).translate(-5, -1, -5).setOrigin(),
        ))

    wireframe = DISP.WireFrame(gal, scale=1000, minViewDistance=1)
    viewer = Controls.Viewer( pos=(0,0,-10),
                              center=(int(gal.getWidth()/2), int(gal.getHeight()/2)),
                              moveLeftKey  = cal.keys.K_a,
                              moveRightKey = cal.keys.K_d,
                              moveUpKey    = cal.keys.K_UP,
                              moveDownKey  = cal.keys.K_DOWN,
                              moveFwdKey   = cal.keys.K_w,
                              moveBackKey  = cal.keys.K_x,
                              tiltLeft     = cal.keys.K_COMMA,
                              tiltRight    = cal.keys.K_PERIOD
                             )

    fps = 30
    dt = 1/fps
    t = 0.0
    run = True

    while run:
        if cal.isEventQuit():
            run = False

        keys = cal.keys.getPressed()
        (mPosX, mPosY) = cal.mouse.getPosXY()
        wireframe.scale += -(keys[cal.keys.K_1] - keys[cal.keys.K_2])*10
        viewer.update(keys, mPosX, mPosY, speed=0.1)
        
        gal.clearScreen(Gal.WHITE)
        world.reset()
        world.translate(*viewer.getPosition())
        world.rotate(*viewer.getAttitude())

        ### Draw 3D world
        wireframe.draw(world)

        ### Display output
        gal.refreshDisplay(fps)

    gal.quit()
