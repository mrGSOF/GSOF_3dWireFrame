import math
from GSOF_3dWireFrame.Lib3D import Lib3D as L

LINE_COLOR = (0,0,0)

def net(N=1000, M=1000, dN=100, dM=100, scale=1.0, color=LINE_COLOR) -> dict:
    points = []
    lines = []
    for x in range(N):
        points.append([0, x*dN, 0])
        points.append([M*dM, x*dN, 0])
        
        lines.append([(x*2), (x*2)+1])

    for y in range(M):
        points.append([y*dN, 0, 0])
        points.append([y*dM, N*dN, 0])

        lines.append([N*2+(y*2), N*2+(y*2)+1])

    jsonObject = L.dataToDict(points, lines, scale, color)
    return jsonObject

def sphere(radius, resolution=10, scale=1.0, color=LINE_COLOR):
    points = []
    lines = []

    # Create points
    for i in range(resolution):
        theta = i * math.pi / (resolution - 1)
        for j in range(resolution * 2):
            phi = j * 2 * math.pi / (resolution * 2)
            x = radius * math.sin(theta) * math.cos(phi)
            y = radius * math.sin(theta) * math.sin(phi)
            z = radius * math.cos(theta)
            points.append([x, y, z])

    # Create lines
    for i in range(resolution - 1):
        for j in range(resolution * 2):
            p1 = i * resolution * 2 + j
            p2 = i * resolution * 2 + (j + 1) % (resolution * 2)
            p3 = ((i + 1) * resolution * 2 + j) % (len(points))
            p4 = ((i + 1) * resolution * 2 + (j + 1) % (resolution * 2)) % (len(points))
            lines.extend(((p1, p2), (p1, p3), (p2, p4)))

    # Connect the last row
    for j in range(resolution * 2):
        p1 = (resolution - 1) * resolution * 2 + j
        p2 = (resolution - 1) * resolution * 2 + (j + 1) % (resolution * 2)
        lines.append((p1, p2))

    return L.dataToDict(points, lines, scale, color)

def rectangle(X, Y, Z, scale=1.0, color=LINE_COLOR):
    X = 0.5*X
    Y = 0.5*Y
    X = 0.5*Z

    points = [
        [-X, Y,-Z], #<0
        [ X, Y,-Z], #<1
        [ X, Y, Z], #<2
        [-X, Y, Z], #<3

        [-X,-Y,-Z], #<4
        [ X,-Y,-Z], #<5
        [ X,-Y, Z], #<6
        [-X,-Y, Z], #<7
        ]
    
    lines = [[0,1],
             [1,2],
             [2,3],
             [3,0],

             [4,5],
             [5,6],
             [6,7],
             [7,4],

             [0,4],
             [1,5],
             [2,6],
             [3,7],
             ]

    return L.dataToDict(points, lines, scale, color)

def pyramid(X=1.0, Y=1.0, Z=1.0, scale=1.0, color=LINE_COLOR):
    X = 0.5*X
    Z = 0.5*Z

    points = [
        [-X, 0,-Z], #<0 Base
        [ X, 0,-Z], #<1
        [ X, 0, Z], #<2
        [-X, 0, Z], #<3
        [ 0, Y, 0], #<4 Point
        ]
    
    lines = [[0,1],
             [1,2],
             [2,3],
             [3,0],

             [0,4],
             [1,4],
             [2,4],
             [3,4],
             ]

    return L.dataToDict(points, lines, scale, color)

def mountainsHorizon(r=1.0, deg=360.0, dDeg=10, Y=1.0, stdY=1.0, color=LINE_COLOR):
    anchors = [(0, 0.05), (20, 0.1256), (40, 0.2111), (60, 0.4824), (80, 0.2764),
    (100, 0.1005), (120, 0.3317), (140, 0.6985), (160, 0.6432), (180, 0.4523),
    (200, 0.3518), (220, 0.6482), (240, 1.0), (260, 0.9447), (280, 0.6181),
    (300, 0.4523), (320, 0.6935), (340, 0.8744), (360, 0.7035), (380, 0.4422),
    (400, 0.2513), (420, 0.5377), (440, 0.7839), (460, 0.5779), (480, 0.3367),
    (500, 0.201), (520, 0.4372), (540, 0.8442), (560, 0.794), (580, 0.5377),
    (600, 0.3518), (620, 0.598), (640, 0.799), (660, 0.5829), (680, 0.407),
    (700, 0.3015), (720, 0.4472), (740, 0.3065), (760, 0.206), (780, 0.0955)]
    
    n = len(anchors)
    rad  = deg*math.pi/180
    dRad = rad/n
    pointsA = [0]*n
    pointsB = [0]*n
    for i in range(0,n):
        rad = i*dRad
        pointsA[i] = [r*math.sin(rad), Y*anchors[i][1], -r*math.cos(rad)]
        pointsB[i] = [r*math.sin(rad), 0.0, -r*math.cos(rad)]

    lines = [0]*2*n
    for i in range(0,n):
        if i == (n-1):
            lines[i] = [i,0]
            lines[i+n] = [i+n,n]
        else:
            lines[i] = [i, i+1]
            lines[i+n] = [i+n,i+n+1]

    return L.dataToDict(pointsA+pointsB, lines, 1, color)

if __name__ == "__main__":
    print(len(sphere(1000, 25)))
