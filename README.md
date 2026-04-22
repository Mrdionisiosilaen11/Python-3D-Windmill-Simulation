# 🌬️ Python 3D Windmill Physics Simulation

> **Eksperimen Grafika Komputer** | Porting dari C++ ke Python  
> Implementasi grafika 3D interaktif menggunakan **Python, Pygame, dan PyOpenGL** dengan sistem fisika inersia.

---

## 📋 Deskripsi Project

Project ini adalah simulasi **Lanskap Kincir Angin 3D** yang di-porting sepenuhnya ke bahasa Python. Dibangun menggunakan library **PyOpenGL** untuk rendering grafis dan **Pygame** untuk manajemen *window* serta *event handling*. 

Aplikasi ini mendemonstrasikan implementasi pencahayaan Phong, hierarki transformasi objek, efek kabut (*depth fog*), dan UI *overlay* modern menggunakan render teks Pygame tanpa memerlukan library GLUT usang.

## ✨ Fitur Utama

- **Fisika Inersia Realistis:** Rotasi baling-baling dipengaruhi oleh massa kincir dan kecepatan angin global.
- **Kamera Navigasi Orbit 3D:** Kontrol kamera 360 derajat menggunakan drag klik kiri mouse dan *scroll* untuk zoom.
- **Dynamic Terrain & Weather:** Lanskap perbukitan bergelombang yang dihiasi efek kabut (*Fog*) dan sistem partikel angin.
- **HUD Pygame:** Informasi kecepatan angin ditampilkan menggunakan sistem font native dari Pygame.

---

## 🏗️ Struktur Direktori

    Python_Windmill_3D/
    ├── camera.py        # Logika sistem kamera orbit
    ├── lighting.py      # Konfigurasi cahaya matahari, fog, & material
    ├── terrain.py       # Rendering lanskap perbukitan & visualisasi angin
    ├── windmill.py      # Struktur objek, render kubus manual, & fisika
    ├── main.py          # Entry point, game loop Pygame, & UI
    ├── .gitignore       # Pengecualian cache Python
    └── README.md

---

## ⚙️ Panduan Instalasi & Cara Menjalankan

### 1. Prasyarat (Requirements)
Pastikan Anda sudah menginstal Python 3.x. Buka terminal/CMD dan instal library yang dibutuhkan:

    pip install PyOpenGL PyOpenGL_accelerate pygame

### 2. Cara Menjalankan Aplikasi
Buka terminal di dalam direktori project ini, lalu jalankan perintah:

    python main.py

---

## 🎮 Kontrol Aplikasi

| Input | Fungsi |
|-------|--------|
| **Mouse Kiri (Tahan & Geser)** | Memutar sudut pandang kamera (Orbit) |
| **Mouse Scroll Wheel** | Zoom In / Zoom Out kamera |
| **Tombol `+` / `=`** | Meningkatkan kecepatan angin global |
| **Tombol `-` / `_`** | Menurunkan kecepatan angin global |
| **Tombol `ESC`** | Menutup/Keluar dari aplikasi |

---
