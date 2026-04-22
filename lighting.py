from OpenGL.GL import *

class Lighting:
    @staticmethod
    def init():
        glEnable(GL_LIGHTING)
        glEnable(GL_LIGHT0)
        glEnable(GL_COLOR_MATERIAL)
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_NORMALIZE)

        # Efek Kabut (Fog)
        glEnable(GL_FOG)
        glFogfv(GL_FOG_COLOR, [0.75, 0.85, 0.95, 1.0])
        glFogi(GL_FOG_MODE, GL_EXP2)
        glFogf(GL_FOG_DENSITY, 0.012)
        
        Lighting.update()

    @staticmethod
    def update():
        glLightfv(GL_LIGHT0, GL_POSITION, [30.0, 60.0, 40.0, 1.0])
        glLightfv(GL_LIGHT0, GL_AMBIENT, [0.2, 0.2, 0.2, 1.0])
        glLightfv(GL_LIGHT0, GL_DIFFUSE, [1.0, 1.0, 0.9, 1.0])
        glLightfv(GL_LIGHT0, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])

    @staticmethod
    def set_default_material():
        glMaterialfv(GL_FRONT, GL_SPECULAR, [0.0, 0.0, 0.0, 1.0])
        glMaterialf(GL_FRONT, GL_SHININESS, 0.0)

    @staticmethod
    def set_blades_material():
        glMaterialfv(GL_FRONT, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])
        glMaterialf(GL_FRONT, GL_SHININESS, 100.0)
        glColor3f(0.1, 0.4, 0.9) # Biru Baling-baling

    @staticmethod
    def set_body_material():
        Lighting.set_default_material()
        glColor3f(0.95, 0.95, 0.9) # Krem/Putih Tiang

    @staticmethod
    def set_terrain_material():
        Lighting.set_default_material()