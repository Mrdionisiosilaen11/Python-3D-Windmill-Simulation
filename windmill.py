from OpenGL.GL import *
from OpenGL.GLU import *
from lighting import Lighting

class Windmill:
    def __init__(self, x=0.0, y=0.0, z=0.0, scale=1.0):
        self.posX = x
        self.posY = y
        self.posZ = z
        self.scale = scale
        self.mass = scale * scale * scale # Fisika: Massa berdasarkan volume
        self.blade_angle = 0.0
        self.current_speed = 0.0

    def update(self, wind_power):
        target_speed = wind_power / (self.mass * 0.5)
        acceleration = 0.02 / self.mass 

        if self.current_speed < target_speed:
            self.current_speed += acceleration
        elif self.current_speed > target_speed:
            self.current_speed -= acceleration

        if wind_power <= 0.01:
            self.current_speed *= 0.99 # Gesekan udara

        self.blade_angle += self.current_speed
        if self.blade_angle > 360.0:
            self.blade_angle -= 360.0

    def draw(self):
        glPushMatrix()
        glTranslatef(self.posX, self.posY, self.posZ)
        glScalef(self.scale, self.scale, self.scale)
        
        Lighting.set_body_material()
        self._draw_base()
        self._draw_tower()
        self._draw_nacelle()

        glPushMatrix()
        glTranslatef(0.0, 9.5, 1.2)
        glRotatef(self.blade_angle, 0.0, 0.0, 1.0)
        self._draw_hub()
        
        Lighting.set_blades_material()
        self._draw_blades()
        glPopMatrix()

        glPopMatrix()

    # --- FUNGSI PENGGANTI GLUT ---
    def _draw_cube(self):
        glBegin(GL_QUADS)
        # Depan
        glNormal3f(0.0, 0.0, 1.0)
        glVertex3f(-0.5, -0.5, 0.5); glVertex3f(0.5, -0.5, 0.5)
        glVertex3f(0.5, 0.5, 0.5); glVertex3f(-0.5, 0.5, 0.5)
        # Belakang
        glNormal3f(0.0, 0.0, -1.0)
        glVertex3f(-0.5, -0.5, -0.5); glVertex3f(-0.5, 0.5, -0.5)
        glVertex3f(0.5, 0.5, -0.5); glVertex3f(0.5, -0.5, -0.5)
        # Atas
        glNormal3f(0.0, 1.0, 0.0)
        glVertex3f(-0.5, 0.5, -0.5); glVertex3f(-0.5, 0.5, 0.5)
        glVertex3f(0.5, 0.5, 0.5); glVertex3f(0.5, 0.5, -0.5)
        # Bawah
        glNormal3f(0.0, -1.0, 0.0)
        glVertex3f(-0.5, -0.5, -0.5); glVertex3f(0.5, -0.5, -0.5)
        glVertex3f(0.5, -0.5, 0.5); glVertex3f(-0.5, -0.5, 0.5)
        # Kanan
        glNormal3f(1.0, 0.0, 0.0)
        glVertex3f(0.5, -0.5, -0.5); glVertex3f(0.5, 0.5, -0.5)
        glVertex3f(0.5, 0.5, 0.5); glVertex3f(0.5, -0.5, 0.5)
        # Kiri
        glNormal3f(-1.0, 0.0, 0.0)
        glVertex3f(-0.5, -0.5, -0.5); glVertex3f(-0.5, -0.5, 0.5)
        glVertex3f(-0.5, 0.5, 0.5); glVertex3f(-0.5, 0.5, -0.5)
        glEnd()

    def _draw_base(self):
        glPushMatrix()
        glScalef(2.0, 0.2, 2.0)
        self._draw_cube()
        glPopMatrix()

    def _draw_tower(self):
        glPushMatrix()
        glRotatef(-90, 1, 0, 0)
        quad = gluNewQuadric()
        gluCylinder(quad, 0.5, 0.3, 9.0, 20, 20)
        gluDeleteQuadric(quad)
        glPopMatrix()

    def _draw_nacelle(self):
        glPushMatrix()
        glTranslatef(0.0, 9.5, 0.5)
        glScalef(1.0, 1.0, 1.8)
        self._draw_cube()
        glPopMatrix()

    def _draw_hub(self):
        quad = gluNewQuadric()
        gluSphere(quad, 0.4, 16, 16)
        gluDeleteQuadric(quad)

    def _draw_blade(self, offset_angle):
        glPushMatrix()
        glRotatef(offset_angle, 0, 0, 1)
        glTranslatef(0.0, 2.5, 0.0)
        glScalef(0.4, 5.0, 0.1)
        self._draw_cube()
        glPopMatrix()

    def _draw_blades(self):
        self._draw_blade(0.0)
        self._draw_blade(120.0)
        self._draw_blade(240.0)