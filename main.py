import turtle
from math import cos, sin, sqrt, exp
from objects import Cube, Sphere

FOV = 100
print("Generating...")
OBJECTS = [Sphere((0, 0, 0), 7)]
print("Generated")

DOT_A = False # Shows each dot on top
DOT_B = False # Renders each dot
COLOR = False # Shades and colors objects
SHADE = False # Shades objects colorlessly
TRANSPARENT = False # Objects are transparent / no faces 
WIRES = True # Shows wireframe

LIGHTS = [(5, 1, 1, 2), (1, 1, 5, 5), ]

# Create turtle,
pointer = turtle.Turtle()

# Turn off move time, makes drawing instant,
turtle.tracer(0, 0)
pointer.up()

camera = [0, 0, 8, 0, 0, 0]

def rotate(x, y, r):
    s, c = sin(r), cos(r)
    return x * c - y * s, \
            x * s + y * c

sigmoid = lambda x: 1 / (1 + exp(10-x))
limit = lambda x: max(min(x, 1), 0)

pointer.hideturtle()

def light(vertex, normalization = sigmoid):
    return sum((x := [(1 - normalization(sqrt(
          (vertex[0] - light[0]) ** 2
        + (vertex[1] - light[1]) ** 2
        + (vertex[2] - light[2]) ** 2
    ) - light[3])) * light[3] for light in LIGHTS])) / len(x)

def updatelight(vertex, color, normalization = sigmoid):
    #pointer.fillcolor((1, 1, 1))
    #return
    if TRANSPARENT: 
        pointer.end_fill()
        return
    x = limit(light(vertex, normalization))
    if COLOR: pointer.fillcolor(tuple(x * c for c in color))
    elif SHADE: pointer.fillcolor(tuple(x for _ in range(3)))
    else: pointer.fillcolor((1, 1, 1))

while True:
    # Clear screen,
    pointer.clear()

    # Draw
    points = []
    gpoints = []
    triangles = []
    for obj in OBJECTS:
        for triangle in obj.triangles:
            triangles.append([[]])
            for vertex in triangle:
                # Get the X, Y, Z coords out of the vertex iterator,
                x, y, z = obj.vertexes[vertex]

                # Rotate,
                x, z = rotate(x, z, obj.rotation[0])
                y, z = rotate(y, z, obj.rotation[1])
                x, y = rotate(x, y, obj.rotation[2])

                d = sqrt((camera[0] - x) ** 2 + (camera[1] - y) ** 2 + (camera[2] - z) ** 2)

                x += camera[0]
                y += camera[1]
                z += camera[2]

                # Perspective formula,
                f = FOV / z if z != 0 else 0
                sx, sy = x * f, y * f

                # Add point,
                triangles[-1].append((
                    sx,
                    sy,
                    x - camera[0],
                    y - camera[1],
                    z - camera[2]
                ))
                triangles[-1][0].append(d)
            triangles[-1][0] = sum(triangles[-1][0]) / len(triangles[-1][0])

    def anon(x):
        return (gpoints[x[0]][2] + gpoints[x[1]][2] + gpoints[x[2]][2]) / 3
    triangles = list(sorted(triangles, key = lambda x: x[0]))
    for triangle in triangles:
        pointer.goto(triangle[1][0], triangle[1][1])
        center = tuple(triangle[1][i] + triangle[2][i] + triangle[3][i] / 3 for i in range(2, 5))
        if WIRES: pointer.pendown()
        if DOT_B: pointer.dot()
        pointer.begin_fill()
        updatelight(center, obj.color)
        pointer.goto(triangle[2][0], triangle[2][1])
        if DOT_B: pointer.dot()
        pointer.goto(triangle[3][0], triangle[3][1])
        if DOT_B: pointer.dot()
        pointer.goto(triangle[1][0], triangle[1][1])
        pointer.end_fill()
        pointer.penup()
    for obj in OBJECTS:
        if DOT_A:
            for vertex in obj.vertexes:
                x, y, z = vertex

                # Rotate,
                x, z = rotate(x, z, obj.rotation[0])
                y, z = rotate(y, z, obj.rotation[1])
                x, y = rotate(x, y, obj.rotation[2])

                rotate(rotate(x, z, obj.rotation[0]).x, y, obj.rotation[2])

                d = sqrt((camera[0] - x) ** 2 + (camera[1] - y) ** 2 + (camera[2] - z) ** 2)

                x += camera[0]
                y += camera[1]
                z += camera[2]

                # Perspective formula,
                f = FOV / z
                sx, sy = x * f, y * f

                pointer.goto((sx, sy))
                pointer.dot()

        # -- TICK

        #obj.rotation[0] += 0.011
        obj.rotation[1] -= 0.01
        #obj.rotation[0] += 0.001

    # Update,
    turtle.update()
    