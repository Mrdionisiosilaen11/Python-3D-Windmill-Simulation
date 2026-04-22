import math
import random
from OpenGL.GL import *
from lighting import Lighting

# List global untuk menyimpan posisi partikel angin
wind_particles = []

class Terrain:
    @staticmethod
    def get_h(x, z):
        return 1.2 * (math.sin(x * 0.15) + math.cos(z * 0.15))

    @staticmethod
    def draw():
        Lighting.set_terrain_material()
        glBegin(GL_QUADS)
        # Menggambar tanah berbukit
        for z in range(-60, 60):
            for x in range(-60, 60):
                h1 = Terrain.get_h(x, z)
                h2 = Terrain.get_h(x + 1, z)
                h3 = Terrain.get_h(x + 1, z + 1)
                h4 = Terrain.get_h(x, z + 1)

                glColor3f(0.1, 0.4 + (h1 * 0.1), 0.1)
                glVertex3f(x, h1, z)
                glVertex3f(x + 1, h2, z)
                glVertex3f(x + 1, h3, z + 1)
                glVertex3f(x, h4, z + 1)
        glEnd()

        # Visualisasi Partikel Angin
        global wind_particles
        if not wind_particles:
            for _ in range(150):
                wind_particles.append([random.randint(-60, 60), 6.0, random.randint(-60, 60)])

        glDisable(GL_LIGHTING)
        glColor4f(1.0, 1.0, 1.0, 0.4)
        glBegin(GL_LINES)
        for p in wind_particles:
            glVertex3f(p[0], p[1], p[2])
            glVertex3f(p[0] + 0.8, p[1], p[2])
            p[0] += 0.3
            if p[0] > 60:
                p[0] = -60
        glEnd()
        glEnable(GL_LIGHTING)