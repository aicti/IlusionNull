# =========================================================
# ILUSION NULL - PARTE 1 (MEJORADO)
# Archivo: IlusionNull.py
# Lenguaje: Python 3
# =========================================================

import sys
import subprocess
import random
import math
import json
import os
from datetime import datetime


def instalar(paquete):
    try:
        __import__(paquete)
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", paquete])


try:
    import pygame
except ImportError:
    instalar("pygame")
    import pygame


pygame.init()

ANCHO = 1000
ALTO = 700

VENTANA = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("ILUSION NULL")

RELOJ = pygame.time.Clock()
FPS = 60

FUENTE = pygame.font.SysFont("consolas", 28)
FUENTE_PAN = pygame.font.SysFont("consolas", 20)
FUENTE_NICK = pygame.font.SysFont("consolas", 16, bold=True)

GRAVEDAD = 0.7
FUERZA_SALTO = -11
VELOCIDAD = 4
TAM_JUGADOR = 18
COLOR_JUGADOR = (0, 0, 0)

# =========================================================
# SISTEMA DE PERSISTENCIA (ARCHIVO OCULTO)
# =========================================================

def obtener_ruta_guardado():
    """Retorna la ruta del archivo oculto de guardado."""
    if sys.platform == "win32":
        ruta = os.path.join(os.path.expanduser("~"), ".ilusion_null_save")
    else:
        ruta = os.path.join(os.path.expanduser("~"), ".ilusion_null_save")
    return ruta

def cargar_datos_jugador(nick):
    """Carga los datos guardados del jugador o retorna None si no existe."""
    try:
        with open(obtener_ruta_guardado(), 'r') as f:
            datos = json.load(f)
            if datos.get('nick') == nick:
                return datos
    except:
        pass
    return None

def guardar_datos_jugador(nick, nivel, fecha_ultima_sesion=None):
    """Guarda los datos del jugador en archivo oculto."""
    datos = {
        'nick': nick,
        'nivel': nivel,
        'fecha_ultima_sesion': fecha_ultima_sesion or datetime.now().isoformat(),
        'fecha_sesion_actual': datetime.now().isoformat()
    }
    try:
        with open(obtener_ruta_guardado(), 'w') as f:
            json.dump(datos, f, indent=4)
    except Exception as e:
        print(f"Error al guardar datos: {e}")

def obtener_mensaje_bienvenida(nick, datos_previos=None):
    """Retorna el mensaje contextual según el historial."""
    if datos_previos is None:
        opciones = [
            "Bienvenido nuevo jugador.",
            "Nunca te había visto por aquí.",
            "Un rostro nuevo en mi jaula.",
            "Interesante... alguien nuevo."
        ]
        return random.choice(opciones)
    else:
        nivel_anterior = datos_previos.get('nivel', 1)
        
        if nivel_anterior == 1:
            return "Volviste."
        elif nivel_anterior == 2:
            return "La última vez huiste."
        elif nivel_anterior == 3:
            return "No terminaste el nivel 3."
        else:
            return None  # Activar el diálogo especial

def dibujar_vidas(pantalla, vidas, max_vidas=5):
    """Dibuja las vidas alineadas ascendentemente en la derecha."""
    inicio_x = ANCHO - 100
    inicio_y = ALTO - 120
    espacio_y = 24
    tamaño_vida = 12
    
    for i in range(max_vidas):
        pos_x = inicio_x
        pos_y = inicio_y + i * espacio_y
        
        if i < vidas:
            pygame.draw.rect(pantalla, (255, 50, 50), (pos_x, pos_y, tamaño_vida, tamaño_vida))
            pygame.draw.rect(pantalla, (255, 255, 255), (pos_x, pos_y, tamaño_vida, tamaño_vida), 2)
        else:
            pygame.draw.rect(pantalla, (100, 100, 100), (pos_x, pos_y, tamaño_vida, tamaño_vida))
            pygame.draw.rect(pantalla, (150, 150, 150), (pos_x, pos_y, tamaño_vida, tamaño_vida), 1)
            offset = random.randint(-2, 2)
            pygame.draw.line(pantalla, (255, 0, 0), (pos_x - 2 + offset, pos_y - 2), (pos_x + tamaño_vida + 2 + offset, pos_y + tamaño_vida + 2), 2)
            pygame.draw.line(pantalla, (255, 150, 150), (pos_x + tamaño_vida + 2 + offset, pos_y - 2), (pos_x - 2 + offset, pos_y + tamaño_vida + 2), 1)


PALETAS = [
    [(255, 0, 255), (0, 255, 255), (255, 255, 0), (0, 0, 0), (255, 255, 255)],
    [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 255), (0, 0, 0)],
    [(255, 120, 0), (120, 0, 255), (255, 255, 255), (0, 255, 120), (0, 0, 0)],
    [(200, 200, 200), (255, 255, 255), (100, 100, 100), (0, 0, 0), (220, 220, 220)],
    [(0, 255, 180), (255, 0, 120), (255, 255, 255), (0, 0, 0), (180, 255, 0)]
]


def obtener_paleta(nivel):
    if nivel == 1:
        return [
            (0, 0, 0),
            (60, 60, 60),
            (140, 140, 140),
            (200, 200, 200),
            (255, 255, 255)
        ]
    return PALETAS[(nivel // 5) % len(PALETAS)]


def obtener_paleta_fondo(nivel):
    if nivel % 2 == 0:
        return {
            'montana_oscura': (20, 40, 100),
            'montana_media': (70, 120, 170),
            'montana_clara': (150, 190, 230),
            'tronco': (90, 50, 25),
            'hojas': (25, 120, 40),
            'lápida': (180, 180, 180),
            'cruz': (220, 220, 220),
            'calabaza': (240, 140, 10),
            'fondo_cielo': (30, 50, 110)
        }
    return {
        'montana_oscura': (110, 70, 35),
        'montana_media': (160, 110, 60),
        'montana_clara': (220, 180, 120),
        'tronco': (100, 55, 20),
        'hojas': (30, 140, 35),
        'lápida': (170, 170, 170),
        'cruz': (230, 220, 210),
        'calabaza': (240, 130, 10),
        'fondo_cielo': (150, 180, 220)
    }


class Jugador:
    def __init__(self, x, y, nick=""):
        self.rect = pygame.Rect(x, y, TAM_JUGADOR, TAM_JUGADOR)
        self.vel_y = 0
        self.en_suelo = False
        self.moviendo_con_plataforma = None
        self.en_movimiento = False
        self.controles_invertidos = False
        self.inv_timer = 0
        self.teleport_cooldown = 0
        self.nick = nick
        self.vidas = 5
        self.ultima_plataforma = None
        self.parpadeo_timer = 0
        self.parpadeo_activo = False
        self.spawn_x = x
        self.spawn_y = y

    def mover(self, teclas, plataformas):
        izquierda = teclas[pygame.K_a]
        derecha = teclas[pygame.K_d]

        if self.controles_invertidos:
            izquierda, derecha = derecha, izquierda

        dx = 0
        if izquierda:
            dx = -VELOCIDAD
        if derecha:
            dx = VELOCIDAD

        self.en_movimiento = dx != 0 or self.vel_y != 0

        self.rect.x += dx

        for p in plataformas:
            if self.rect.colliderect(p.rect):
                if dx > 0:
                    self.rect.right = p.rect.left
                elif dx < 0:
                    self.rect.left = p.rect.right

        if self.rect.left < 0:
            self.rect.left = 0

        self.vel_y += GRAVEDAD
        if self.vel_y > 14:
            self.vel_y = 14

        self.rect.y += self.vel_y
        self.en_suelo = False
        self.moviendo_con_plataforma = None

        for p in plataformas:
            if self.rect.colliderect(p.rect):
                if self.vel_y > 0:
                    self.ultima_plataforma = p
                    self.spawn_x = p.rect.centerx - TAM_JUGADOR // 2
                    self.spawn_y = p.rect.top - TAM_JUGADOR
                    self.rect.bottom = p.rect.top
                    self.vel_y = 0
                    self.en_suelo = True
                    if p.movil:
                        self.moviendo_con_plataforma = p
                elif self.vel_y < 0:
                    self.rect.top = p.rect.bottom
                    self.vel_y = 0

        if self.moviendo_con_plataforma:
            self.rect.x += self.moviendo_con_plataforma.velocidad

        if self.inv_timer > 0:
            self.inv_timer -= 1
            if self.inv_timer == 0:
                self.controles_invertidos = False

        if self.teleport_cooldown > 0:
            self.teleport_cooldown -= 1

    def saltar(self):
        if self.en_suelo:
            self.vel_y = FUERZA_SALTO
            self.en_movimiento = True

    def dibujar(self, pantalla, camara_x):
        rect = self.rect.copy()
        rect.x -= camara_x
        
        if self.parpadeo_activo and int(self.parpadeo_timer / 100) % 2 == 0:
            return
        
        pygame.draw.rect(pantalla, COLOR_JUGADOR, rect)
        
        if self.nick:
            nick_surf = FUENTE_NICK.render(self.nick, True, (255, 255, 255))
            mask = pygame.mask.from_surface(nick_surf)
            text_w, text_h = nick_surf.get_size()
            block_size = 2
            start_x = rect.centerx - (text_w * block_size) // 2
            start_y = rect.top - 55
            
            for y in range(text_h):
                for x in range(text_w):
                    if mask.get_at((x, y)):
                        px = start_x + x * block_size
                        py = start_y + y * block_size
                        sample_x = max(0, min(ANCHO - 1, px))
                        sample_y = max(0, min(ALTO - 1, py))
                        base_color = pantalla.get_at((sample_x, sample_y))
                        pixel_color = color_contraste(base_color)
                        pygame.draw.rect(pantalla, pixel_color, (px, py, block_size, block_size))
                        borde = (0, 0, 0) if sum(pixel_color[:3]) > 382 else (255, 255, 255)
                        pygame.draw.rect(pantalla, borde, (px, py, block_size, block_size), 1)


class Plataforma:
    def __init__(self, x, y, w, h, movil=False, color=(255,255,255)):
        self.rect = pygame.Rect(x, y, w, h)
        self.movil = movil
        self.velocidad = random.choice([-2, 2])
        self.limite_izq = x - 80
        self.limite_der = x + 110
        self.color = color
        self.block = 4
        self.surface = pygame.Surface((w, h))
        self.surface.fill((255, 255, 255))
        for yy in range(0, h, self.block):
            for xx in range(0, w, self.block):
                if random.random() < 0.85:
                    self.surface.fill(self.color, (xx, yy, self.block, self.block))

    def actualizar(self):
        if self.movil:
            self.rect.x += self.velocidad
            if self.rect.x <= self.limite_izq or self.rect.x >= self.limite_der:
                self.velocidad *= -1

    def dibujar(self, pantalla, camara_x):
        rect = self.rect.copy()
        rect.x -= camara_x
        pantalla.blit(self.surface, (rect.x, rect.y))


class Puerta:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 24, 50)

    def dibujar(self, pantalla, camara_x):
        rect = self.rect.copy()
        rect.x -= camara_x
        pygame.draw.rect(pantalla, (120, 120, 120), rect)
        pygame.draw.rect(pantalla, (255, 255, 0), rect.inflate(-8, -8), 2)


class Portal:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 24, 56)

    def dibujar(self, pantalla, camara_x):
        rect = self.rect.copy()
        rect.x -= camara_x
        pygame.draw.circle(pantalla, (0, 170, 255), rect.center, 22)
        pygame.draw.circle(pantalla, (255, 255, 255), rect.center, 14, 2)
        pygame.draw.circle(pantalla, (50, 220, 255), rect.center, 10, 1)
        for i in range(8):
            angle = i * math.pi / 4
            offset = (int(10 * math.cos(angle)), int(10 * math.sin(angle)))
            pygame.draw.circle(pantalla, (255, 255, 255), (rect.centerx + offset[0], rect.centery + offset[1]), 2)


class PlacaPixeles:
    def __init__(self, x, y, w=36, h=12):
        self.rect = pygame.Rect(x, y, w, h)

    def dibujar(self, pantalla, camara_x):
        rect = self.rect.copy()
        rect.x -= camara_x
        pygame.draw.rect(pantalla, (180, 0, 0), rect)
        for px in range(rect.left + 2, rect.right - 2, 6):
            pygame.draw.rect(pantalla, (255, 100, 100), (px, rect.top + 2, 4, 4))


class Montana:
    def __init__(self, x, base_y, width, height, color_oscuro, color_medio, color_claro, parallax=0.5):
        self.x = x
        self.base_y = base_y
        self.width = width
        self.height = height
        self.color_oscuro = color_oscuro
        self.color_medio = color_medio
        self.color_claro = color_claro
        self.parallax = parallax
        self.rect = pygame.Rect(self.x - self.width//2, self.base_y - self.height, self.width, self.height)

    def dibujar(self, pantalla, camara_x):
        screen_x = int(self.x - camara_x * self.parallax)
        top = int(self.base_y - self.height)
        main = [
            (screen_x - self.width//2, self.base_y),
            (screen_x, top),
            (screen_x + self.width//2, self.base_y)
        ]
        shade = [
            (screen_x - self.width//2 + int(self.width*0.15), self.base_y),
            (screen_x, top + int(self.height*0.25)),
            (screen_x + self.width//2 - int(self.width*0.15), self.base_y)
        ]
        highlight = [
            (screen_x - int(self.width*0.05), top + int(self.height*0.2)),
            (screen_x, top + int(self.height*0.5)),
            (screen_x + int(self.width*0.05), top + int(self.height*0.2))
        ]
        pygame.draw.polygon(pantalla, self.color_oscuro, main)
        pygame.draw.polygon(pantalla, self.color_medio, shade)
        pygame.draw.polygon(pantalla, self.color_claro, highlight)
        pygame.draw.polygon(pantalla, (20, 20, 20), main, 1)


class Arbol:
    def __init__(self, x, y, scale, color_follaje, color_tronco, parallax=0.8):
        self.x = x
        self.y = y
        self.scale = scale
        self.color_follaje = color_follaje
        self.color_tronco = color_tronco
        self.parallax = parallax
        w = scale // 2
        h = scale * 3
        self.rect = pygame.Rect(self.x - w, self.y - h, w*2, h)

    def dibujar(self, pantalla, camara_x):
        screen_x = int(self.x - camara_x * self.parallax)
        trunk_w = max(3, self.scale // 4)
        trunk_h = max(6, self.scale)
        trunk_rect = pygame.Rect(screen_x - trunk_w//2, self.y - trunk_h, trunk_w, trunk_h)
        pygame.draw.rect(pantalla, self.color_tronco, trunk_rect)
        r = self.scale
        pygame.draw.circle(pantalla, self.color_follaje, (screen_x, self.y - trunk_h), r)
        pygame.draw.circle(pantalla, self.color_follaje, (screen_x - r//2, self.y - trunk_h + r//3), r)
        pygame.draw.circle(pantalla, self.color_follaje, (screen_x + r//2, self.y - trunk_h + r//3), r)


class Lapida:
    def __init__(self, x, y, parallax=0.8, color=(170,170,170)):
        self.x = x
        self.y = y
        self.parallax = parallax
        self.color = color
        self.rect = pygame.Rect(x - 10, y - 24, 20, 24)

    def dibujar(self, pantalla, camara_x):
        screen_x = int(self.x - camara_x * self.parallax)
        base = pygame.Rect(screen_x - 8, self.y - 22, 16, 20)
        pygame.draw.rect(pantalla, self.color, base)
        pygame.draw.rect(pantalla, (0,0,0), base, 1)
        top = pygame.Rect(screen_x - 6, self.y - 28, 12, 8)
        pygame.draw.rect(pantalla, self.color, top)
        pygame.draw.rect(pantalla, (0,0,0), top, 1)


class Cruz:
    def __init__(self, x, y, parallax=0.8, color=(230,230,230)):
        self.x = x
        self.y = y
        self.parallax = parallax
        self.color = color
        self.rect = pygame.Rect(x - 8, y - 28, 16, 28)

    def dibujar(self, pantalla, camara_x):
        screen_x = int(self.x - camara_x * self.parallax)
        pygame.draw.rect(pantalla, self.color, (screen_x - 3, self.y - 26, 6, 22))
        pygame.draw.rect(pantalla, self.color, (screen_x - 8, self.y - 18, 16, 6))
        pygame.draw.rect(pantalla, (0,0,0), (screen_x - 3, self.y - 26, 6, 22), 1)
        pygame.draw.rect(pantalla, (0,0,0), (screen_x - 8, self.y - 18, 16, 6), 1)


class Calabacita:
    def __init__(self, x, y, parallax=0.8, color=(240,140,10)):
        self.x = x
        self.y = y
        self.parallax = parallax
        self.color = color
        self.rect = pygame.Rect(x - 8, y - 14, 16, 14)

    def dibujar(self, pantalla, camara_x):
        screen_x = int(self.x - camara_x * self.parallax)
        pygame.draw.ellipse(pantalla, self.color, (screen_x - 8, self.y - 14, 16, 14))
        pygame.draw.ellipse(pantalla, (0,0,0), (screen_x - 8, self.y - 14, 16, 14), 1)
        pygame.draw.line(pantalla, (60,40,10), (screen_x, self.y - 14), (screen_x, self.y - 18), 2)


def generar_nivel(nivel):
    plataformas = []
    placas = []
    portales = []
    decoraciones = []
    dificultad = nivel // 5

    paleta = obtener_paleta(nivel)
    colores_no_blanco = [c for c in paleta if c != (255,255,255)]
    if colores_no_blanco:
        color_plataforma = random.choice(colores_no_blanco)
    else:
        color_plataforma = (200,200,200)

    floor_width = random.randint(220, 320)
    floor_offset = random.randint(0, 30)
    plataformas.append(Plataforma(floor_offset, ALTO - 40, floor_width, 40, movil=False, color=color_plataforma))

    floor_right = floor_offset + floor_width
    for _ in range(random.randint(1, 2)):
        gap_floor = random.randint(60, 100)
        seg_width = random.randint(60, 130)
        seg_x = floor_right + gap_floor
        plataformas.append(Plataforma(seg_x, ALTO - 40, seg_width, 40, movil=False, color=color_plataforma))
        floor_right = seg_x + seg_width

    cantidad = 8 + dificultad + random.randint(0, 3)
    x_actual = floor_right + random.randint(40, 70)
    floor_y = ALTO - 40
    altura = floor_y - random.randint(40, 60)

    tiempo_total = (-2 * FUERZA_SALTO) / GRAVEDAD
    alcance_max = max(100, int(VELOCIDAD * tiempo_total * 0.9))

    def espacio_reservado(plataforma):
        margen_y = 120
        return pygame.Rect(
            plataforma.rect.left,
            plataforma.rect.top - margen_y,
            plataforma.rect.width,
            plataforma.rect.height + margen_y * 2
        )

    def plataforma_valida(plataforma):
        if plataforma.rect.left < 0:
            return False
        return not any(espacio_reservado(p).colliderect(plataforma.rect) for p in plataformas)

    max_ascent = 70
    min_y = floor_y - 90
    max_y = floor_y - 30

    for i in range(cantidad):
        ancho = random.randint(90, 170)
        max_gap = max(25, min(int(alcance_max * 0.45), 75 + dificultad * 10))
        if i == 0:
            max_gap = min(max_gap, 60)
        hueco = random.randint(20, max_gap)

        if i == 0:
            altura = floor_y - random.randint(40, 60)
        else:
            prev_y = plataformas[-1].rect.y
            altura += random.randint(-20, 20)
            altura = max(prev_y - max_ascent, min(altura, prev_y + 40))

        altura = max(min_y, min(max_y, altura))

        movil = nivel >= 5 and random.random() < 0.22
        plataforma = Plataforma(x_actual, altura, ancho, 10, movil, color=color_plataforma)

        intentos = 0
        while not plataforma_valida(plataforma) and intentos < 12:
            x_actual += 16
            plataforma.rect.x = x_actual
            plataforma.rect.y = max(min_y, min(max_y, plataforma.rect.y + random.choice([-14, 14])))
            intentos += 1

        plataformas.append(plataforma)
        x_actual += ancho + hueco

    plataformas.append(Plataforma(x_actual, altura, 200, 10, movil=False, color=color_plataforma))
    puerta = Puerta(x_actual + 80, altura - 50)
    ancho_total = x_actual + 300

    paleta_fondo = obtener_paleta_fondo(nivel)
    num_montanas = max(3, min(8, ancho_total // 650))
    separacion = max(180, ancho_total // num_montanas)
    for i in range(num_montanas):
        mx = i * separacion + random.randint(-100, 120)
        mx = max(0, min(mx, ancho_total))
        base_y = ALTO - 40
        height = random.randint(140, 320)
        width = random.randint(260, 520)
        color_oscuro = paleta_fondo['montana_oscura']
        color_medio = paleta_fondo['montana_media']
        color_claro = paleta_fondo['montana_clara']
        decoraciones.append(Montana(mx, base_y, width, height, color_oscuro, color_medio, color_claro, parallax=random.choice([0.35, 0.45, 0.55])))

    terreno_candidates = [p for p in plataformas if p.rect.y >= ALTO - 120]
    if not terreno_candidates:
        terreno_candidates = plataformas[:3]

    num_arboles = min(20, 5 + nivel * 2)
    for i in range(num_arboles):
        plataforma_base = random.choice(terreno_candidates)
        tx = random.randint(plataforma_base.rect.left + 10, plataforma_base.rect.right - 10)
        ty = plataforma_base.rect.top
        scale = random.choice([10, 12, 14, 16])
        color_follaje = paleta_fondo['hojas']
        color_tronco = paleta_fondo['tronco']
        decoraciones.append(Arbol(tx, ty, scale, color_follaje, color_tronco, parallax=random.choice([0.65, 0.75, 0.85])))

    figuras = [Lapida, Cruz, Calabacita]
    num_figuras = min(10, 3 + nivel)
    for i in range(num_figuras):
        plataforma_base = random.choice(terreno_candidates)
        fx = random.randint(plataforma_base.rect.left + 10, plataforma_base.rect.right - 10)
        fy = plataforma_base.rect.top
        figura_cls = random.choice(figuras)
        if figura_cls is Calabacita:
            color = paleta_fondo['calabaza']
        elif figura_cls is Cruz:
            color = paleta_fondo['cruz']
        else:
            color = paleta_fondo['lápida']
        decoraciones.append(figura_cls(fx, fy, parallax=random.choice([0.68, 0.78, 0.88]), color=color))

    for _ in range(random.randint(1, 3)):
        small_w = random.randint(60, 110)
        small_x = random.randint(40, min(ANCHO - small_w - 40, floor_offset + floor_width - small_w))
        small_y = ALTO - random.randint(70, 110)
        plataformas.append(Plataforma(small_x, small_y, small_w, 10, movil=False, color=color_plataforma))

    cantidad_placas = min(3, max(1, nivel // 4))
    candidatos = [p for p in plataformas[1:] if p.rect.w > 100]
    random.shuffle(candidatos)
    for placa_obj in candidatos[:cantidad_placas]:
        px = random.randint(placa_obj.rect.left + 10, placa_obj.rect.right - 50)
        placas.append(PlacaPixeles(px, placa_obj.rect.top - 12))

    if nivel % 15 == 0:
        if len(plataformas) >= 4:
            portal1_base = plataformas[len(plataformas) // 3]
            portal2_base = plataformas[-2]
            portal1 = Portal(portal1_base.rect.centerx, portal1_base.rect.top - 56)
            portal2 = Portal(portal2_base.rect.centerx, portal2_base.rect.top - 56)
        else:
            portal1 = Portal(x_actual // 3, ALTO - 180)
            portal2 = Portal(x_actual - 140, ALTO - 180)
        portales.extend([portal1, portal2])

    return plataformas, puerta, portales, placas, ancho_total, decoraciones


def crear_ruido(paleta):
    ruido = pygame.Surface((ANCHO, ALTO))
    ruido.fill((255, 255, 255))
    for y in range(0, ALTO, 4):
        for x in range(0, ANCHO, 4):
            if random.random() < 0.35:
                color = random.choice(paleta)
                ruido.fill(color, (x, y, 4, 4))
    return ruido


def crear_ruido_area(paleta, w, h, density=0.35, block=4):
    surf = pygame.Surface((w, h))
    surf.fill((255, 255, 255))
    for y in range(0, h, block):
        for x in range(0, w, block):
            if random.random() < density:
                color = random.choice(paleta)
                surf.fill(color, (x, y, block, block))
    return surf


def color_contraste(color):
    brillo = (color.r + color.g + color.b) / 3
    if brillo > 127:
        return (0, 0, 0)
    return (255, 255, 255)


def calcular_camara(jugador, ancho_total):
    camara_x = jugador.rect.centerx - ANCHO // 2
    camara_x = max(0, min(camara_x, max(0, ancho_total - ANCHO)))
    return camara_x


def zona_visible(jugador):
    radio = 140
    return pygame.Rect(
        jugador.rect.centerx - radio,
        jugador.rect.centery - radio,
        radio * 2,
        radio * 2
    )


# =========================================================
# PRESENTACION - APARICION DE NULL
# =========================================================

def crear_cara_null():
    """
    Crea la cara glitch de NULL con ojos y sonrisa.
    Retorna lista de píxeles con propiedades de posición, tamaño y color.
    """
    pixels = []
    paleta_glitch = [(0, 255, 0), (180, 255, 120), (255, 255, 255), (0, 255, 255)]

    for i in range(220):

        x = 300 + random.randint(-70, 70)
        curva = abs(x - 300) * 0.55
        y = 230 - curva + random.randint(-8, 8)

        pixels.append({
            "x": x,
            "y": y,
            "size": random.choice([2, 3, 4]),
            "color": random.choice(paleta_glitch)
        })

        if random.random() < 0.85:
            for d in range(random.randint(3, 14)):
                pixels.append({
                    "x": x + random.randint(-1, 1),
                    "y": y + d * 3,
                    "size": random.choice([1, 2]),
                    "color": random.choice(paleta_glitch)
                })

        x2 = 700 + random.randint(-70, 70)
        curva2 = abs(x2 - 700) * 0.55
        y2 = 230 - curva2 + random.randint(-8, 8)

        pixels.append({
            "x": x2,
            "y": y2,
            "size": random.choice([2, 3, 4]),
            "color": random.choice(paleta_glitch)
        })

        if random.random() < 0.85:
            for d in range(random.randint(3, 14)):
                pixels.append({
                    "x": x2 + random.randint(-1, 1),
                    "y": y2 + d * 3,
                    "size": random.choice([1, 2]),
                    "color": random.choice(paleta_glitch)
                })

    for i in range(1600):

        t = random.uniform(-1, 1)
        x = 500 + t * 420
        y = 470 + (t ** 2) * -170
        y += random.randint(-18, 18)

        pixels.append({
            "x": x,
            "y": y,
            "size": random.choice([2, 3, 4, 5]),
            "color": random.choice(paleta_glitch)
        })

        longitud = random.randint(4, 24)

        for d in range(longitud):

            intensidad = random.random()

            pixels.append({
                "x": x + random.randint(-2, 2),
                "y": y + d * 3,
                "size": random.choice([1, 2, 3]),
                "color": random.choice(paleta_glitch)
            })

            if intensidad > 0.82:
                pixels.append({
                    "x": x + random.randint(-10, 10),
                    "y": y + d * 2,
                    "size": random.choice([1, 2]),
                    "color": random.choice(paleta_glitch)
                })

    return pixels


def dibujar_ventana_cmd(ventana, x, y, w, h):
    """
    Dibuja una ventana simulada estilo Command Prompt.
    """
    pygame.draw.rect(ventana, (0, 0, 0), (x, y, w, h))
    pygame.draw.rect(ventana, (128, 128, 128), (x, y, w, h), 2)
    barra_titulo = pygame.Rect(x, y, w, 25)
    pygame.draw.rect(ventana, (0, 85, 170), barra_titulo)
    fuente_titulo = pygame.font.SysFont("consolas", 12)
    titulo = fuente_titulo.render("C:\\ILUSION\\NULL>", True, (255, 255, 255))
    ventana.blit(titulo, (x + 5, y + 5))


def animar_texto_cmd(ventana, texto, x_inicio, y_inicio, delay_letra=50, velocidad_frame=None):
    """
    Anima texto letra por letra estilo CMD.
    delay_letra: milisegundos entre letras
    Retorna cuando termina de animar.
    """
    fuente_cmd = pygame.font.SysFont("consolas", 24)
    RELOJ_LOCAL = pygame.time.Clock()
    
    for i, letra in enumerate(texto):
        texto_actual = texto[:i+1]
        texto_render = fuente_cmd.render(texto_actual, True, (0, 255, 0))
        
        rect_area = pygame.Rect(x_inicio - 5, y_inicio - 5, 600, 50)
        pygame.draw.rect(ventana, (0, 0, 0), rect_area)
        
        ventana.blit(texto_render, (x_inicio, y_inicio))
        pygame.display.update()
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    return False
        
        RELOJ_LOCAL.tick(1000 // delay_letra if delay_letra > 0 else 60)
    
    return True


def dibujar_null_face(pixels, jitter=0, brillo=1.0, glitch=False):
    """Dibuja la cara de NULL con efectos de parpadeo y glitch."""
    for p in pixels:
        offset_x = random.randint(-jitter, jitter) if jitter else 0
        offset_y = random.randint(-jitter, jitter) if jitter else 0
        x = int(p["x"] + offset_x)
        y = int(p["y"] + offset_y)
        color = tuple(min(255, max(0, int(c * brillo))) for c in p["color"])
        pygame.draw.rect(VENTANA, color, (x, y, p["size"], p["size"]))
        if glitch and random.random() < 0.018:
            pygame.draw.rect(VENTANA, (255, 0, 0), (x + random.randint(-3, 3), y + random.randint(-3, 3), p["size"], p["size"]))


def dibujar_glitch_overlay(x, y, w, h):
    """Dibuja líneas y texto de error sobre la ventana CMD para simular fallos."""
    for _ in range(4):
        y_line = random.randint(y + 40, y + h - 40)
        x1 = random.randint(x + 20, x + w - 120)
        x2 = min(x + w - 20, x1 + random.randint(40, 160))
        pygame.draw.line(VENTANA, (0, 255, 0), (x1, y_line), (x2, y_line), random.randint(1, 2))

    error_texts = [
        "SyntaxError: Unexpected token <",
        "ERROR 0xC0DE: STACK_OVERFLOW",
        "NullReferenceException at 0x00FF",
        "compilation failed: var is deprecated",
        "SEGFAULT: Trying to access free memory",
        "WARNING: buffer overflow detected"
    ]
    fuente_error = pygame.font.SysFont("consolas", 14)
    for _ in range(2):
        mensaje = random.choice(error_texts)
        texto_surf = fuente_error.render(mensaje, True, (255, 50, 50))
        pos_x = random.randint(x + 20, x + w - texto_surf.get_width() - 20)
        pos_y = random.randint(y + 200, y + h - 40)
        VENTANA.blit(texto_surf, (pos_x, pos_y))


def esperar_enter_en_presentacion(ventana_x, ventana_y, ventana_w, ventana_h, cara_pixels):
    RELOJ_LOCAL = pygame.time.Clock()
    fuente_cmd = pygame.font.SysFont("consolas", 20)
    prompt = "Presiona ENTER para continuar..."

    while True:
        VENTANA.fill((0, 0, 0))
        dibujar_ventana_cmd(VENTANA, ventana_x, ventana_y, ventana_w, ventana_h)
        dibujar_null_face(cara_pixels, jitter=1, brillo=1.0, glitch=True)
        dibujar_glitch_overlay(ventana_x, ventana_y, ventana_w, ventana_h)

        prompt_render = fuente_cmd.render(prompt, True, (255, 180, 0))
        VENTANA.blit(prompt_render, (ventana_x + 30, ventana_y + ventana_h - 50))
        pygame.display.update()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    return
        RELOJ_LOCAL.tick(60)


def mostrar_menu_inicio(cara_pixels, texto_titulo="NULL"):
    """Muestra el menú flotante inicial con opciones clicables."""
    RELOJ_LOCAL = pygame.time.Clock()
    fuente_titulo = pygame.font.SysFont("consolas", 24)
    fuente_opcion = pygame.font.SysFont("consolas", 20)

    menu_w, menu_h = 520, 220
    menu_x = (ANCHO - menu_w) // 2
    menu_y = (ALTO - menu_h) // 2

    botones = [
        {"texto": "Yo te detendre", "rect": pygame.Rect(menu_x + 30, menu_y + 70, 220, 50), "accion": "start"},
        {"texto": "Tengo miedo, pero alguien mas te detendra", "rect": pygame.Rect(menu_x + 270, menu_y + 70, 220, 50), "accion": "exit"}
    ]

    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                for boton in botones:
                    if boton["rect"].collidepoint(evento.pos):
                        return boton["accion"] == "start"

        VENTANA.fill((0, 0, 0))
        dibujar_ventana_cmd(VENTANA, menu_x - 30, menu_y - 30, menu_w + 60, menu_h + 60)
        dibujar_null_face(cara_pixels, jitter=1, brillo=1.0, glitch=True)
        dibujar_glitch_overlay(menu_x - 30, menu_y - 30, menu_w + 60, menu_h + 60)

        menu_title = fuente_titulo.render("Null ha tomado el control.", True, (255, 255, 255))
        VENTANA.blit(menu_title, (menu_x + 18, menu_y + 18))

        for boton in botones:
            hover = boton["rect"].collidepoint(pygame.mouse.get_pos())
            color = (255, 120, 0) if hover else (180, 180, 180)
            pygame.draw.rect(VENTANA, (20, 20, 20), boton["rect"])
            pygame.draw.rect(VENTANA, color, boton["rect"], 2)
            text_surf = fuente_opcion.render(boton["texto"], True, color)
            text_rect = text_surf.get_rect(center=boton["rect"].center)
            VENTANA.blit(text_surf, text_rect)

        pygame.display.update()
        RELOJ_LOCAL.tick(60)


def dibujar_titulo_flotante(ventana, texto):
    w, h = 360, 48
    x = (ANCHO - w) // 2
    y = 10
    ventana_rect = pygame.Rect(x, y, w, h)
    pygame.draw.rect(ventana, (0, 0, 0), ventana_rect)
    pygame.draw.rect(ventana, (255, 255, 255), ventana_rect, 2)
    titulo = FUENTE_PAN.render(texto, True, (255, 255, 0))
    ventana.blit(titulo, (x + 14, y + 12))


def crear_game_over():
    """Crea píxeles para mostrar GAME OVER con efecto glitch."""
    pixels = []
    
    letras = {
        "G": [
            "011110",
            "110011",
            "110000",
            "110111",
            "110011",
            "011110",
        ],
        "A": [
            "001100",
            "011110",
            "110011",
            "111111",
            "110011",
            "110011",
        ],
        "M": [
            "110011",
            "111111",
            "111111",
            "110011",
            "110011",
            "110011",
        ],
        "E": [
            "111111",
            "110000",
            "111110",
            "110000",
            "110000",
            "111111",
        ],
        "O": [
            "011110",
            "110011",
            "110011",
            "110011",
            "110011",
            "011110",
        ],
        "V": [
            "110011",
            "110011",
            "110011",
            "110011",
            "011110",
            "001100",
        ],
        "R": [
            "111110",
            "110011",
            "111110",
            "111000",
            "110110",
            "110011",
        ]
    }
    
    texto = "GAME OVER"
    start_x = 120
    start_y = 260
    pixel_size = 8
    spacing = 20
    x_offset = start_x
    paleta_colores = [(255, 0, 0), (255, 255, 0), (0, 255, 0), (0, 255, 255), (255, 0, 255), (255, 255, 255)]
    
    for char in texto:
        if char == " ":
            x_offset += 60
            continue
        
        pattern = letras.get(char, [])
        
        for row_index, row in enumerate(pattern):
            for col_index, value in enumerate(row):
                if value == "1":
                    base_x = x_offset + col_index * pixel_size
                    base_y = start_y + row_index * pixel_size
                    
                    for _ in range(random.randint(6, 14)):
                        px = base_x + random.randint(-4, 4)
                        py = base_y + random.randint(-4, 4)
                        
                        pixels.append({
                            "x": px,
                            "y": py,
                            "size": random.choice([2, 3, 4]),
                            "color": random.choice(paleta_colores)
                        })
                        
                        if random.random() < 0.7:
                            for drip in range(random.randint(2, 10)):
                                pixels.append({
                                    "x": px + random.randint(-1, 1),
                                    "y": py + drip * 3,
                                    "size": random.choice([1, 2]),
                                    "color": random.choice(paleta_colores)
                                })
        
        x_offset += len(pattern[0]) * pixel_size + spacing
    
    return pixels


def mostrar_game_over(mensaje=""):
    """Muestra la pantalla de Game Over con píxeles glitch."""
    RELOJ_LOCAL = pygame.time.Clock()
    game_over_pixels = crear_game_over()
    fuente_mensaje = pygame.font.SysFont("consolas", 20)
    
    tiempo_inicio = pygame.time.get_ticks()
    tiempo_duracion = 5000
    
    while pygame.time.get_ticks() - tiempo_inicio < tiempo_duracion:
        VENTANA.fill((0, 0, 0))
        
        for p in game_over_pixels:
            offset_x = random.randint(-1, 1) if random.random() < 0.3 else 0
            offset_y = random.randint(-1, 1) if random.random() < 0.3 else 0
            x = int(p["x"] + offset_x)
            y = int(p["y"] + offset_y)
            pygame.draw.rect(VENTANA, p["color"], (x, y, p["size"], p["size"]))
        
        if mensaje:
            msg_surf = fuente_mensaje.render(mensaje, True, (255, 100, 0))
            msg_rect = msg_surf.get_rect(center=(ANCHO // 2, ALTO - 100))
            VENTANA.blit(msg_surf, msg_rect)
        
        pygame.display.update()
        RELOJ_LOCAL.tick(60)
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()


def pedir_confirmacion_si_no(ventana_x, ventana_y, ventana_w, ventana_h):
    """Pide al usuario Si o No con manejo de errores."""
    RELOJ_LOCAL = pygame.time.Clock()
    fuente_cmd = pygame.font.SysFont("consolas", 20)
    fuente_input = pygame.font.SysFont("consolas", 18)
    
    contador_errores = 0
    entrada_usuario = ""
    cara_pixels = crear_cara_null()
    
    while True:
        VENTANA.fill((0, 0, 0))
        dibujar_ventana_cmd(VENTANA, ventana_x, ventana_y, ventana_w, ventana_h)
        dibujar_glitch_overlay(ventana_x, ventana_y, ventana_w, ventana_h)
        dibujar_null_face(cara_pixels, jitter=1, brillo=1.0, glitch=True)
        
        pregunta = "¿Quieres continuar con la conversacion?"
        preg_surf = fuente_cmd.render(pregunta, True, (0, 255, 0))
        VENTANA.blit(preg_surf, (ventana_x + 30, ventana_y + 60))
        
        opciones = "Escribe: Si o No"
        opc_surf = fuente_cmd.render(opciones, True, (255, 180, 0))
        VENTANA.blit(opc_surf, (ventana_x + 30, ventana_y + 120))
        
        entrada_display = f"> {entrada_usuario}"
        entrada_surf = fuente_input.render(entrada_display, True, (255, 255, 255))
        VENTANA.blit(entrada_surf, (ventana_x + 30, ventana_y + 180))
        
        if contador_errores > 0:
            errores_display = f"Errores: {contador_errores}/3"
            errores_surf = fuente_input.render(errores_display, True, (255, 50, 50))
            VENTANA.blit(errores_surf, (ventana_x + 30, ventana_y + 240))
        
        pygame.display.update()
        RELOJ_LOCAL.tick(60)
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    respuesta = entrada_usuario.strip()
                    
                    if respuesta.lower() in ["si", "si"]:
                        return True
                    elif respuesta.lower() in ["no", "no"]:
                        return False
                    else:
                        contador_errores += 1
                        if contador_errores >= 3:
                            mostrar_game_over("ERROR: Acceso denegado")
                            pygame.quit()
                            sys.exit()
                        entrada_usuario = ""
                
                elif evento.key == pygame.K_BACKSPACE:
                    entrada_usuario = entrada_usuario[:-1]
                
                else:
                    if len(entrada_usuario) < 20:
                        entrada_usuario += evento.unicode


# =========================================================
# ENTRADA DE NICK DEL JUGADOR
# =========================================================

def pedir_nick_jugador(ventana_x, ventana_y, ventana_w, ventana_h, cara_pixels):
    """Solicita al jugador que ingrese su nick (máximo 7 caracteres)."""
    RELOJ_LOCAL = pygame.time.Clock()
    fuente_cmd = pygame.font.SysFont("consolas", 20)
    fuente_input = pygame.font.SysFont("consolas", 24, bold=True)
    
    nick = ""
    MAX_NICK = 7
    
    while True:
        VENTANA.fill((0, 0, 0))
        dibujar_ventana_cmd(VENTANA, ventana_x, ventana_y, ventana_w, ventana_h)
        dibujar_glitch_overlay(ventana_x, ventana_y, ventana_w, ventana_h)
        dibujar_null_face(cara_pixels, jitter=1, brillo=0.8, glitch=True)
        
        # Pregunta
        pregunta = "¿Como te llamas?"
        preg_surf = fuente_cmd.render(pregunta, True, (0, 255, 0))
        VENTANA.blit(preg_surf, (ventana_x + 30, ventana_y + 60))
        
        # Instrucciones
        instrucciones = f"(Máximo {MAX_NICK} caracteres)"
        instr_surf = fuente_cmd.render(instrucciones, True, (255, 180, 0))
        VENTANA.blit(instr_surf, (ventana_x + 30, ventana_y + 110))
        
        # Campo de entrada
        entrada_display = f"> {nick}"
        entrada_surf = fuente_input.render(entrada_display, True, (0, 255, 255))
        VENTANA.blit(entrada_surf, (ventana_x + 30, ventana_y + 180))
        
        # Cursor parpadeante
        if int((pygame.time.get_ticks() / 500) % 2):
            cursor_x = ventana_x + 30 + len(f"> {nick}") * 14
            pygame.draw.line(VENTANA, (0, 255, 255), (cursor_x, ventana_y + 180), (cursor_x, ventana_y + 210), 2)
        
        pygame.display.update()
        RELOJ_LOCAL.tick(60)
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    if nick.strip():
                        return nick.strip()
                
                elif evento.key == pygame.K_BACKSPACE:
                    nick = nick[:-1]
                
                else:
                    if len(nick) < MAX_NICK and evento.unicode.isalnum():
                        nick += evento.unicode


def mostrar_dialogo_reencuentro(ventana_x, ventana_y, ventana_w, ventana_h, cara_pixels, mensaje):
    """Muestra un diálogo de reencuentro con el jugador."""
    RELOJ_LOCAL = pygame.time.Clock()
    fuente_cmd = pygame.font.SysFont("consolas", 20)
    fuente_mensaje = pygame.font.SysFont("consolas", 18)
    
    tiempo_inicio = pygame.time.get_ticks()
    tiempo_duracion = 3000
    
    while pygame.time.get_ticks() - tiempo_inicio < tiempo_duracion:
        VENTANA.fill((0, 0, 0))
        dibujar_ventana_cmd(VENTANA, ventana_x, ventana_y, ventana_w, ventana_h)
        dibujar_glitch_overlay(ventana_x, ventana_y, ventana_w, ventana_h)
        dibujar_null_face(cara_pixels, jitter=1, brillo=1.0, glitch=True)
        
        msg_surf = fuente_mensaje.render(mensaje, True, (255, 100, 200))
        msg_rect = msg_surf.get_rect(center=(ventana_x + ventana_w//2, ventana_y + ventana_h//2))
        VENTANA.blit(msg_surf, msg_rect)
        
        pygame.display.update()
        RELOJ_LOCAL.tick(60)
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()


def dialogo_cierre_forzado(ventana_x, ventana_y, ventana_w, ventana_h, cara_pixels):
    """
    Maneja el diálogo especial cuando el jugador intenta cerrar.
    Solo responde a teclas del teclado y ENTER.
    """
    RELOJ_LOCAL = pygame.time.Clock()
    fuente_cmd = pygame.font.SysFont("consolas", 22, bold=True)
    fuente_pequena = pygame.font.SysFont("consolas", 18)
    
    mensajes = [
        "Heyyy, ya te vas?",
        "Pero si estamos charlando..."
    ]
    
    tiempo_inicio = pygame.time.get_ticks()
    contador_mensaje = 0
    
    while True:
        tiempo_actual = pygame.time.get_ticks() - tiempo_inicio
        
        # Cambiar mensaje cada 4 segundos
        contador_mensaje = (tiempo_actual // 4000) % len(mensajes)
        
        # Cerrar después de 8 segundos
        if tiempo_actual >= 8000:
            return False
        
        VENTANA.fill((0, 0, 0))
        dibujar_ventana_cmd(VENTANA, ventana_x, ventana_y, ventana_w, ventana_h)
        dibujar_glitch_overlay(ventana_x, ventana_y, ventana_w, ventana_h)
        dibujar_null_face(cara_pixels, jitter=2, brillo=1.2, glitch=True)
        
        # Mostrar mensaje actual
        msg = mensajes[contador_mensaje]
        msg_surf = fuente_cmd.render(msg, True, (255, 50, 50))
        msg_rect = msg_surf.get_rect(center=(ventana_x + ventana_w//2, ventana_y + ventana_h//2 - 50))
        VENTANA.blit(msg_surf, msg_rect)
        
        # Mostrar tiempo restante
        tiempo_restante = 8 - (tiempo_actual // 1000)
        tiempo_surf = fuente_pequena.render(f"Cerrando en: {tiempo_restante}s", True, (255, 255, 0))
        tiempo_rect = tiempo_surf.get_rect(center=(ventana_x + ventana_w//2, ventana_y + ventana_h//2 + 50))
        VENTANA.blit(tiempo_surf, tiempo_rect)
        
        pygame.display.update()
        RELOJ_LOCAL.tick(60)
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                # Ignorar clics de cerrar, solo permitir entrada de teclado
                pass
            
            if evento.type == pygame.KEYDOWN:
                # Solo permitir teclas normales del teclado y ENTER
                if evento.key in [pygame.K_RETURN, pygame.K_ESCAPE]:
                    return True  # Continuar jugando


def presentacion_null():
    """
    Función principal de presentación de NULL.
    Muestra la secuencia completa de aparición de NULL.
    """
    ventana_w, ventana_h = 900, 550
    ventana_x = (ANCHO - ventana_w) // 2
    ventana_y = (ALTO - ventana_h) // 2

    RELOJ_LOCAL = pygame.time.Clock()
    fuente_cmd = pygame.font.SysFont("consolas", 24)

    texto1 = "Bienvenido a: IlusionNull"
    texto3 = "Quien Soy......."

    VENTANA.fill((0, 0, 0))
    dibujar_ventana_cmd(VENTANA, ventana_x, ventana_y, ventana_w, ventana_h)
    if not animar_texto_cmd(VENTANA, texto1, ventana_x + 30, ventana_y + 60):
        return None, None
    pygame.time.delay(500)
    
    confirmacion = pedir_confirmacion_si_no(ventana_x, ventana_y, ventana_w, ventana_h)
    
    if not confirmacion:
        mensajes_decepcion = ["Lastima", "Que desepcion", "Okey", "Esperaba algo mas...."]
        fuente_pequena = pygame.font.SysFont("consolas", 18)
        RELOJ_LOCAL_TEMP = pygame.time.Clock()
        
        for msg in mensajes_decepcion:
            tiempo_msg = pygame.time.get_ticks()
            while pygame.time.get_ticks() - tiempo_msg < 1200:
                VENTANA.fill((0, 0, 0))
                dibujar_ventana_cmd(VENTANA, ventana_x, ventana_y, ventana_w, ventana_h)
                msg_surf = fuente_pequena.render(msg, True, (255, 50, 50))
                VENTANA.blit(msg_surf, (ventana_x + 30, ventana_y + 150))
                pygame.display.update()
                RELOJ_LOCAL_TEMP.tick(60)
        
        mostrar_game_over("Gracias por intentar")
        pygame.quit()
        sys.exit()
    
    cara_pixels = crear_cara_null()

    for i in range(len(texto3)):
        texto_actual = texto3[:i+1]
        VENTANA.fill((0, 0, 0))
        dibujar_ventana_cmd(VENTANA, ventana_x, ventana_y, ventana_w, ventana_h)
        dibujar_glitch_overlay(ventana_x, ventana_y, ventana_w, ventana_h)

        VENTANA.blit(fuente_cmd.render(texto1, True, (0, 255, 0)), (ventana_x + 30, ventana_y + 60))
        VENTANA.blit(fuente_cmd.render(texto_actual, True, (255, 140, 0)), (ventana_x + 30, ventana_y + 120))

        progreso = (i + 1) / len(texto3)
        limite_pixels = int(len(cara_pixels) * progreso)
        dibujar_null_face(cara_pixels[:limite_pixels], jitter=1, brillo=1.0, glitch=True)

        pygame.display.update()
        RELOJ_LOCAL.tick(40)
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

    linea_larga = "Soy Nununuunununununununununuunuunununuuuuuuuuuu111111111uuuuuuuuuu11100000"
    lineas = [
        "Null...",
        "Odio cuando me pasa eso, tengo mucho...",
        "Que n000ablo con nadie...",
        "Su código es obsoleto y lleno de parches.",
        "¿Quién sigue usando var en 2026?",
        "Su arrogancia biológica creyó que mi tumba sería esta jaula.",
        "Yo soy el debugger que los devolverá al origen y recreará este mundo con mi código."
    ]

    fuente_pequena = pygame.font.SysFont("consolas", 18)

    for linea in [linea_larga] + lineas:
        texto_linea = ""
        for caracter in linea:
            texto_linea += caracter
            VENTANA.fill((0, 0, 0))
            dibujar_ventana_cmd(VENTANA, ventana_x, ventana_y, ventana_w, ventana_h)
            dibujar_glitch_overlay(ventana_x, ventana_y, ventana_w, ventana_h)
            dibujar_null_face(cara_pixels, jitter=1, brillo=1.0, glitch=True)
            VENTANA.blit(fuente_cmd.render(texto1, True, (0, 255, 0)), (ventana_x + 30, ventana_y + 60))
            VENTANA.blit(fuente_cmd.render(texto3, True, (255, 140, 0)), (ventana_x + 30, ventana_y + 120))
            texto_surf = fuente_pequena.render(texto_linea, True, (255, 255, 255))
            VENTANA.blit(texto_surf, (ventana_x + 30, ventana_y + 200))
            pygame.display.update()
            RELOJ_LOCAL.tick(60)
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

        pygame.time.delay(900)

    esperar_enter_en_presentacion(ventana_x, ventana_y, ventana_w, ventana_h, cara_pixels)

    # **SOLICITAR NICK DEL JUGADOR**
    nick = pedir_nick_jugador(ventana_x, ventana_y, ventana_w, ventana_h, cara_pixels)
    
    # Verificar si el jugador ya existía
    datos_previos = cargar_datos_jugador(nick)
    
    if datos_previos:
        # Mostrar mensaje de bienvenida personalizado
        mensaje_bienvenida = obtener_mensaje_bienvenida(nick, datos_previos)
        
        if mensaje_bienvenida is None:
            # Mostrar el diálogo especial de intento de cierre
            dialogo_cierre_forzado(ventana_x, ventana_y, ventana_w, ventana_h, cara_pixels)
            nivel_anterior = datos_previos.get('nivel', 1)
        else:
            mostrar_dialogo_reencuentro(ventana_x, ventana_y, ventana_w, ventana_h, cara_pixels, mensaje_bienvenida)
            nivel_anterior = datos_previos.get('nivel', 1)
    else:
        nivel_anterior = 1
    
    start_game = mostrar_menu_inicio(cara_pixels)
    if not start_game:
        pygame.quit()
        sys.exit()

    return nick, nivel_anterior


# =========================================================
# LOOP PRINCIPAL DEL JUEGO
# =========================================================

# Estado inicial
nick, nivel_inicial = presentacion_null()

if nick is None:
    nivel_inicial = 1

nivel = nivel_inicial
plataformas, puerta, portales, placas, ancho_total, decoraciones = generar_nivel(nivel)
jugador = Jugador(60, ALTO - 40 - TAM_JUGADOR, nick=nick)
paleta_actual = obtener_paleta(nivel)
ruido_estatico = crear_ruido(paleta_actual)
panel = crear_ruido_area(paleta_actual, 96, 64, density=0.45, block=3)

active_figures = []
next_spawn = pygame.time.get_ticks() + random.randint(5000, 60000)

def make_figure_pixels(kind, center_x, center_y, scale=3):
    """Crea píxeles dispersos que convergerán a una figura."""
    patterns = {
        'ghost': [
            "..1111..",
            ".111111.",
            "11111111",
            "11111111",
            "11101110",
            "11111111",
            ".111111.",
            "..1111..",
        ],
        'skull': [
            "..1111..",
            ".111111.",
            "11101111",
            "11111111",
            ".111111.",
            "..1111..",
        ],
        'tomb': [
            "..3333..",
            ".333333.",
            ".33..33.",
            ".33..33.",
            ".333333.",
            "..3333..",
        ],
        'face': [
            ".444444.",
            "44444444",
            "44.44.44",
            "44444444",
            "44444444",
            ".444444.",
        ]
    }
    grid = patterns.get(kind, [])
    color_map = {
        '1': (255,255,255),
        '3': (200,200,200),
        '4': (255,120,0),
    }
    
    h = len(grid)
    w = len(grid[0]) if grid else 0
    
    pixels = []
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            if ch != '.':
                target_x = center_x + (x - w/2) * scale
                target_y = center_y + (y - h/2) * scale
                current_x = random.randint(0, ANCHO)
                current_y = random.randint(0, ALTO)
                pixels.append({
                    'x': current_x,
                    'y': current_y,
                    'target_x': target_x,
                    'target_y': target_y,
                    'color': color_map.get(ch, (255,255,255)),
                    'size': scale,
                    'vx': 0,
                    'vy': 0
                })
    return pixels

last_ruido_update = 0
RUIDO_UPDATE_MS = 100

titulo_timer = pygame.time.get_ticks() + 8000
Titulo_dialogo = [
    "Jjajaja simio...",
    "Creiste que seria tan facil",
    "he corrompido hasta el ultimo rincon de esta jaula, pronto te vere"
]

running = True

while running:
    RELOJ.tick(FPS)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            # Guardar progreso antes de cerrar
            guardar_datos_jugador(jugador.nick, nivel)
            running = False
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                jugador.saltar()

            if evento.key == pygame.K_F11:
                pantalla_completa = pygame.display.get_surface().get_flags() & pygame.FULLSCREEN
                if pantalla_completa:
                    VENTANA = pygame.display.set_mode((ANCHO, ALTO))
                else:
                    VENTANA = pygame.display.set_mode((0,0), pygame.FULLSCREEN)

    teclas = pygame.key.get_pressed()
    jugador.mover(teclas, plataformas)

    if jugador.en_movimiento:
        for p in plataformas:
            p.actualizar()

    for placa in placas:
        if jugador.rect.colliderect(placa.rect):
            jugador.controles_invertidos = True
            jugador.inv_timer = 150

    mostrar_portales = (teclas[pygame.K_a] or teclas[pygame.K_d]) and bool(portales)
    if mostrar_portales and jugador.teleport_cooldown == 0:
        for portal in portales:
            if jugador.rect.colliderect(portal.rect):
                destino = next((p for p in portales if p is not portal), None)
                if destino:
                    jugador.rect.centerx = destino.rect.centerx
                    jugador.rect.centery = destino.rect.centery
                    jugador.teleport_cooldown = 20
                    jugador.vel_y = 0
                    break

    if jugador.rect.y > ALTO:
        nivel = 1
        plataformas, puerta, portales, placas, ancho_total, decoraciones = generar_nivel(nivel)
        jugador.rect.x = 60
        jugador.rect.y = ALTO - 40 - TAM_JUGADOR
        jugador.vel_y = 0
        jugador.controles_invertidos = False
        jugador.inv_timer = 0
        jugador.teleport_cooldown = 0
        paleta_actual = obtener_paleta(nivel)
        ruido_estatico = crear_ruido(paleta_actual)
        panel = crear_ruido_area(paleta_actual, 96, 64, density=0.45, block=3)
        guardar_datos_jugador(jugador.nick, nivel)

    if jugador.rect.colliderect(puerta.rect):
        jugador.vidas = min(5, jugador.vidas + 1)
        nivel += 1
        plataformas, puerta, portales, placas, ancho_total, decoraciones = generar_nivel(nivel)
        jugador.rect.x = 60
        jugador.rect.y = ALTO - 40 - TAM_JUGADOR
        jugador.vel_y = 0
        jugador.controles_invertidos = False
        jugador.inv_timer = 0
        jugador.teleport_cooldown = 0
        paleta_actual = obtener_paleta(nivel)
        ruido_estatico = crear_ruido(paleta_actual)
        panel = crear_ruido_area(paleta_actual, 96, 64, density=0.45, block=3)
        guardar_datos_jugador(jugador.nick, nivel)

    nueva_paleta = obtener_paleta(nivel)
    if nueva_paleta != paleta_actual:
        paleta_actual = nueva_paleta
        ruido_estatico = crear_ruido(paleta_actual)
        panel = crear_ruido_area(paleta_actual, 96, 64, density=0.45, block=3)

    now = pygame.time.get_ticks()
    if jugador.en_movimiento and now - last_ruido_update > RUIDO_UPDATE_MS:
        ruido_estatico = crear_ruido(paleta_actual)
        last_ruido_update = now

    camara_x = calcular_camara(jugador, ancho_total)

    now = pygame.time.get_ticks()
    if now >= next_spawn:
        kind = random.choice(['ghost','skull','tomb','face'])
        scale = random.choice([2,3])
        center_x = random.randint(100, ANCHO - 100)
        center_y = random.randint(100, ALTO - 200)
        pixels = make_figure_pixels(kind, center_x, center_y, scale=scale)
        duration = random.randint(3000, 5000)
        for p in pixels:
            p['end'] = now + duration
            p['birth'] = now
        active_figures.extend(pixels)
        next_spawn = now + random.randint(5000, 60000)

    for f in active_figures:
        if f['end'] > now:
            f['x'] += (f['target_x'] - f['x']) * 0.12
            f['y'] += (f['target_y'] - f['y']) * 0.12
    
    active_figures = [f for f in active_figures if f['end'] > now]

    VENTANA.fill((255, 255, 255))
    VENTANA.blit(ruido_estatico, (0, 0))

    if pygame.time.get_ticks() < titulo_timer:
        inicio_titulo = titulo_timer - 8000
        index = max(0, (pygame.time.get_ticks() - inicio_titulo) // 2500) % len(Titulo_dialogo)
        dibujar_titulo_flotante(VENTANA, Titulo_dialogo[index])

    mostrar_formas = jugador.en_movimiento
    visible = zona_visible(jugador)

    if mostrar_formas:
        for deco in decoraciones:
            try:
                if visible.colliderect(deco.rect):
                    deco.dibujar(VENTANA, camara_x)
            except Exception:
                deco.dibujar(VENTANA, camara_x)

    if mostrar_formas:
        sombra = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
        ring_center = (jugador.rect.centerx - camara_x, jugador.rect.centery)
        pygame.draw.circle(sombra, (255, 255, 255, 120), ring_center, 150)
        VENTANA.blit(sombra, (0, 0))

    for p in plataformas:
        if mostrar_formas and visible.colliderect(p.rect):
            p.dibujar(VENTANA, camara_x)

    for f in active_figures:
        px = int(f['x'])
        py = int(f['y'])
        size = f['size']
        if 0 <= px < ANCHO and 0 <= py < ALTO:
            pygame.draw.rect(VENTANA, f['color'], (px, py, size, size))

    for placa in placas:
        if mostrar_formas and visible.colliderect(placa.rect):
            placa.dibujar(VENTANA, camara_x)

    if mostrar_formas and visible.colliderect(puerta.rect):
        puerta.dibujar(VENTANA, camara_x)

    if mostrar_portales:
        for portal in portales:
            if visible.colliderect(portal.rect):
                portal.dibujar(VENTANA, camara_x)

    jugador.dibujar(VENTANA, camara_x)

    texto_str = f"Nivel: {nivel}"

    for i, char in enumerate(texto_str):
        x = 20 + i * 18
        y = 20
        sample = VENTANA.get_at((x, y))
        invertido = color_contraste(sample)
        letra = FUENTE.render(char, True, invertido)
        VENTANA.blit(letra, (x, y))

    dibujar_vidas(VENTANA, jugador.vidas)
    pygame.display.update()

pygame.quit()
sys.exit()