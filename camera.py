import math
from OpenGL.GL import *
from OpenGL.GLU import *

class Camera:
    def __init__(self):
        self.yaw = 90.0
        self.pitch = 20.0
        self.radius = 30.0
        self.targetX = 0.0
        self.targetY = 5.0
        self.targetZ = 0.0
        self.posX = 0.0
        self.posY = 0.0
        self.posZ = 0.0
        self.update_position()

    def update_position(self):
        rad_yaw = math.radians(self.yaw)
        rad_pitch = math.radians(self.pitch)
        self.posX = self.targetX + self.radius * math.cos(rad_pitch) * math.cos(rad_yaw)
        self.posY = self.targetY + self.radius * math.sin(rad_pitch)
        self.posZ = self.targetZ + self.radius * math.cos(rad_pitch) * math.sin(rad_yaw)

    def rotate(self, dyaw, dpitch):
        self.yaw += dyaw
        self.pitch += dpitch
        if self.pitch > 89.0: self.pitch = 89.0
        if self.pitch < -89.0: self.pitch = -89.0
        self.update_position()

    def zoom(self, dradius):
        self.radius += dradius
        if self.radius < 5.0: self.radius = 5.0
        if self.radius > 100.0: self.radius = 100.0
        self.update_position()

    def apply(self):
        gluLookAt(self.posX, self.posY, self.posZ,
                  self.targetX, self.targetY, self.targetZ,
                  0, 1, 0)