import math
from collections import OrderedDict


class Quad:
    def __init__(self, corners):
        self.vertexes = corners
        self.triangles = [(0, 1, 2), (0, 3, 2)]

class Cube:
    def __init__(self, origin, size, rotation = [0, 0, 0], color = (255, 255, 255)):
        self.origin = origin
        self.color = tuple(c / 255 for c in color)
        self.rotation = [math.radians(r) for r in rotation]
        x, y, z = self.origin
        s = round(size / 2)
        self.vertexes = [(x - s, y - s, z - s), (x + s, y - s, z - s), (x + s, y + s, z - s), (x - s, y + s, z - s),
                         (x - s, y - s, z + s), (x + s, y - s, z + s), (x + s, y + s, z + s), (x - s, y + s, z + s)]
        self.triangles = [
            (0, 1, 2), (2, 3, 0),
            (0, 4, 5), (5, 1, 0),
            (0, 4, 3), (4, 7, 3),
            (5, 4, 7), (7, 6, 5),
            (7, 6, 3), (6, 2, 3),
            (5, 1, 2), (2, 6, 5)
        ]

class Sphere:
    def __init__(self, origin, size, rotation = [0, 0, 0], color = (255, 255, 255), sub=8):
        self.origin = origin
        self.color = tuple(c / 255 for c in color)
        self.rotation = [math.radians(r) for r in rotation]
        sub = round(sub / 2) * 2
        x, y, z = self.origin
        s = round(size / 2)
        vertices = []
        triangles = []
        g = math.pi / sub
        circle = [(math.cos(i * g) * s, math.sin(i * g) * s) for i in range(sub * 2 + 1)]
        m = int(sub / 2) + 1
        anon = lambda x: s * math.sqrt(sub ** 2 - 4 * x ** 2) / sub
        
        for i in range(-m + 2, m):
            ix = i
            r = anon(i) / s
            rx = anon(i - 1) / s
            rz = anon(i + 1 if i >= m else 0) / s
            for vx in range(len(circle)):
                v = circle[vx]
                vertices.append((v[0] * r + x,  ix / m * s + y, v[1] * r + z))
                vertices.append((v[0] * r + x, -ix / m * s + y, v[1] * r + z))
                for n in (-1, 1):
                    nx = 0 if len(circle) == vx + n else len(circle) - 1 if vx + n < 0 else vx + n
                    o = (v[0] * r + x,  n * ix / m * s + y, v[1] * r + z)
                    a = (v[0] * rx + x,  n * (ix - 1) / m * s + y, v[1] * rx + z)
                    b = (circle[nx][0] * r + x,  n * ix / m * s+ y, circle[nx][1] * r + z)
                    c = (circle[nx][0] * rz + x, n * (ix + 1) / m * s + y, circle[nx][1] * rz + z)
                    triangles.append((o, a, b))
                    triangles.append((o, b, c))
        vertices = list(OrderedDict.fromkeys(vertices))
        self.triangles = []
        for triangle in triangles:
            if triangle in self.triangles: continue
            b = False
            for k in triangle:
                if k not in vertices:
                    b = True
                    break
            if b: continue
            self.triangles.append(list(sorted([
                vertices.index(triangle[0]),
                vertices.index(triangle[1]),
                vertices.index(triangle[2])
            ])))
        t = []
        for triangle in self.triangles:
            if triangle not in t: t.append(triangle)
        self.triangles = t
        self.vertexes = list(vertices)
