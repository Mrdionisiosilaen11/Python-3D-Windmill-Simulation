import sys
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

from camera import Camera
from lighting import Lighting
from terrain import Terrain
from windmill import Windmill

# Fungsi modern untuk render teks menggunakan Pygame Font (Tanpa GLUT)
def draw_hud(x, y, text):
    font = pygame.font.SysFont('arial', 18, bold=True)
    text_surface = font.render(text, True, (255, 255, 255))
    text_data = pygame.image.tostring(text_surface, "RGBA", True)
    
    glDisable(GL_LIGHTING)
    glDisable(GL_DEPTH_TEST)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    
    # Menggambar teks langsung ke koordinat layar
    glWindowPos2f(x, y) 
    glDrawPixels(text_surface.get_width(), text_surface.get_height(), GL_RGBA, GL_UNSIGNED_BYTE, text_data)
    
    glDisable(GL_BLEND)
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)

def main():
    # 1. Inisialisasi Window menggunakan Pygame
    pygame.init()
    pygame.font.init() # Wajib inisialisasi font
    
    display = (1280, 720)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("Windmill Physics - Python Edition")

    # 2. Setup Proyeksi OpenGL (Lensa Kamera 3D)
    glViewport(0, 0, display[0], display[1])
    glMatrixMode(GL_PROJECTION)
    gluPerspective(45.0, (display[0] / display[1]), 0.1, 200.0)
    glMatrixMode(GL_MODELVIEW)

    glClearColor(0.75, 0.85, 0.95, 1.0) # Warna langit

    # 3. Inisialisasi Objek
    Lighting.init()
    cam = Camera()
    mills = [
        Windmill(-20, 0, -15, 0.7),
        Windmill(0, 0, -10, 1.2),
        Windmill(25, 0, -25, 2.0)
    ]

    wind_speed = 2.0
    clock = pygame.time.Clock()

    mouse_down = False
    last_mouse_pos = (0, 0)

    # 4. Main Game Loop (Perputaran Frame)
    while True:
        # Event Handling (Menangkap input)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                elif event.key == pygame.K_EQUALS or event.key == pygame.K_KP_PLUS:
                    wind_speed += 0.5
                elif event.key == pygame.K_MINUS or event.key == pygame.K_KP_MINUS:
                    wind_speed = max(0.0, wind_speed - 0.5)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: # Klik Kiri
                    mouse_down = True
                    last_mouse_pos = pygame.mouse.get_pos()
                elif event.button == 4: # Scroll Atas (Zoom Out)
                    cam.zoom(2.0)
                elif event.button == 5: # Scroll Bawah (Zoom In)
                    cam.zoom(-2.0)
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    mouse_down = False
            elif event.type == pygame.MOUSEMOTION:
                if mouse_down:
                    x, y = pygame.mouse.get_pos()
                    dx = (x - last_mouse_pos[0]) * 0.5
                    dy = (y - last_mouse_pos[1]) * 0.5
                    cam.rotate(dx, dy) # Putar kamera
                    last_mouse_pos = (x, y)

        # Update Fisika Kincir
        for m in mills:
            m.update(wind_speed)

        # Rendering
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()

        cam.apply()
        Lighting.update()
        Terrain.draw()

        for m in mills:
            m.draw()

        # Render UI
        draw_hud(20, 680, f"Kecepatan Angin: {wind_speed:.2f} m/s")
        draw_hud(20, 30, "Mouse Kiri: Putar | Scroll: Zoom | Tombol [+] [-]: Atur Angin | ESC: Keluar")

        # Tampilkan ke layar
        pygame.display.flip()
        clock.tick(60) # Kunci di 60 FPS

if __name__ == '__main__':
    main()