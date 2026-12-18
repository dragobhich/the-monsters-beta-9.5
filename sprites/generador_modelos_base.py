# -*- coding: utf-8 -*-
# MODELOS BASE 32x32 v2 — rediseño con sombreado y detalle (queja del Jefe:
# la v1 parecia de Paint). Motor: degradados, dithering, caras con blanco
# + pupila, jirones, vetas y facetas. Dictado del Jefe intacto.
import zlib, struct, os

RUTA = "/workspace/github__dragobhich__the-monsters-beta-9.5/sprites/"
os.makedirs(RUTA, exist_ok=True)

K = (20, 18, 16, 255)  # contorno

def png(w, h, pix):
    def chunk(typ, data):
        return struct.pack(">I", len(data)) + typ + data + struct.pack(">I", zlib.crc32(typ + data) & 0xffffffff)
    raw = b''.join(b'\x00' + bytes(pix[y * w * 4:(y + 1) * w * 4]) for y in range(h))
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
            + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b''))

def nuevo():
    return bytearray([0, 0, 0, 0] * (32 * 32))

def px(b, x, y, c):
    if 0 <= x < 32 and 0 <= y < 32:
        i = (y * 32 + x) * 4
        b[i:i + 4] = bytes([c[0], c[1], c[2], 255])

def rect(b, x, y, w, h, c):
    for j in range(y, y + h):
        for i in range(x, x + w):
            px(b, i, j, c)

def vgrad(b, x, y, w, h, c1, c2):
    # degradado vertical (luz arriba)
    for j in range(h):
        t = j / max(1, h - 1)
        c = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
        rect(b, x, y + j, w, 1, c)

def hgrad(b, x, y, w, h, c1, c2):
    for i in range(w):
        t = i / max(1, w - 1)
        c = tuple(int(c1[i2] + (c2[i2] - c1[i2]) * t) for i2 in range(3))
        rect(b, x + i, y, 1, h, c)

def oval(b, cx, cy, rx, ry, c):
    for j in range(cy - ry, cy + ry + 1):
        for i in range(cx - rx, cx + rx + 1):
            if ((i - cx) / rx) ** 2 + ((j - cy) / ry) ** 2 <= 1:
                px(b, i, j, c)

def dith(b, x, y, w, h, c, paso=3, ofs=0):
    # textura determinista (pelo, piel, tela)
    for j in range(y, y + h):
        for i in range(x, x + w):
            if (i * 7 + j * 13 + ofs) % paso == 0:
                px(b, i, j, c)

def ojo(b, x, y, pup=(25, 25, 28), blanco=(240, 240, 235)):
    # ojo de 2px: blanco + pupila (cara comun, no dos puntos)
    px(b, x, y, blanco); px(b, x + 1, y, pup)

def ojo_oscuro(b, x, y, c=(35, 30, 38), glint=(240, 240, 240)):
    rect(b, x, y, 2, 2, c); px(b, x, y, glint)

def jiron(b, x, y, w, c):
    # borde de tela rota: dientes irregulares
    for i in range(w):
        if (i + x) % 2 == 0:
            px(b, x + i, y, c)

def contorno(b):
    orig = bytes(b)
    for y in range(32):
        for x in range(32):
            i = (y * 32 + x) * 4
            if orig[i + 3] == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    xx, yy = x + dx, y + dy
                    if 0 <= xx < 32 and 0 <= yy < 32:
                        j = (yy * 32 + xx) * 4
                        if orig[j + 3] != 0:
                            px(b, x, y, K[:3])
                            break

def sombra_suelo(b, x, w):
    for i in range(x, x + w):
        px(b, i, 31, (10, 10, 12))

# ---------------------------------------------------------------- paletas
VERDE_L, VERDE, VERDE_D = (170, 205, 125), (140, 185, 105), (98, 138, 68)
PALIDO, PALIDO_D = (222, 210, 186), (196, 182, 156)
CAM_L, CAM, CAM_D = (152, 158, 150), (122, 128, 120), (92, 98, 92)
JEAN, JEAN_D = (90, 102, 124), (62, 72, 92)
SANGRE, SANGRE_D = (170, 58, 42), (118, 36, 24)
NAR_L, NAR, NAR_D = (255, 145, 85), (255, 107, 53), (205, 66, 22)
BLA, BLA_D = (242, 244, 248), (204, 210, 218)
PIEL_L, PIEL, PIEL_D = (246, 208, 152), (232, 180, 130), (194, 142, 96)
ROS_L, ROS, ROS_D, ROS_DD = (242, 155, 202), (217, 95, 159), (174, 60, 118), (138, 44, 92)
HOJA_L, HOJA_D = (238, 241, 247), (158, 166, 182)
MAD = (74, 58, 42)
MIN_L, MIN, MIN_D, MIN_DD = (158, 180, 200), (120, 142, 164), (86, 106, 128), (62, 78, 98)
ZEIT_L, ZEIT, ZEIT_D = (130, 242, 250), (89, 216, 230), (44, 152, 172)
AZ_L, AZ, AZ_D = (196, 208, 222), (162, 178, 196), (128, 144, 164)
MOST_L, MOST, MOST_D = (198, 162, 98), (168, 134, 72), (126, 98, 50)
GRIS_P, GRIS_P_D = (208, 208, 208), (164, 164, 164)
ROJO_L, ROJO, ROJO_D = (222, 76, 76), (182, 40, 40), (128, 24, 24)

# ============================== 1) ZOMBI ==============================
def zombi():
    b = nuevo()
    # cabeza hundida en los hombros, cara comun
    vgrad(b, 10, 2, 11, 8, VERDE_L, VERDE)
    px(b, 10, 2, VERDE_L); px(b, 20, 2, VERDE)          # redondeo superior
    px(b, 10, 9, VERDE); px(b, 20, 9, VERDE_D)          # redondeo inferior
    rect(b, 12, 3, 7, 1, VERDE_L)                        # brillo frente
    dith(b, 10, 2, 11, 2, VERDE_D, 4, 1)                 # pelo caido a mechones
    ojo(b, 13, 5); ojo(b, 18, 5)                         # ojos blancos + pupila
    rect(b, 13, 4, 2, 1, VERDE_D); rect(b, 18, 4, 2, 1, VERDE_D)  # ojeras
    px(b, 16, 6, VERDE_D)                                # nariz
    rect(b, 11, 7, 9, 2, PALIDO)                         # mandibula palida
    rect(b, 14, 8, 4, 1, (86, 62, 52))                   # boca recta
    px(b, 12, 8, PALIDO_D); px(b, 19, 8, PALIDO_D)
    # joroba detras del cuello
    oval(b, 9, 11, 4, 3, VERDE)
    px(b, 8, 10, VERDE_L)
    # torso: camisa gris ROTA
    vgrad(b, 7, 10, 17, 10, CAM_L, CAM)
    rect(b, 7, 10, 1, 10, CAM_L); rect(b, 23, 10, 1, 10, CAM_D)   # luz izq / sombra der
    rect(b, 13, 10, 5, 1, CAM_D)                         # cuello de la camisa
    rect(b, 12, 13, 5, 4, PALIDO)                        # panza asomada
    rect(b, 12, 13, 5, 1, PALIDO_D)                      # pliegue
    px(b, 12, 14, CAM_D); px(b, 16, 15, CAM_D)           # costuras sueltas
    rect(b, 19, 12, 2, 1, SANGRE); px(b, 20, 13, SANGRE_D)   # salpicadura
    px(b, 9, 16, SANGRE_D); px(b, 10, 15, SANGRE)
    jiron(b, 7, 19, 17, CAM_D)                           # bajo desgarrado
    # brazo izquierdo colgando (manga corta)
    rect(b, 5, 11, 3, 3, CAM); rect(b, 5, 14, 2, 6, VERDE)
    px(b, 5, 13, CAM_L)
    rect(b, 5, 20, 2, 1, VERDE_D)                        # mano
    # brazo derecho adelantado (llegando)
    rect(b, 24, 11, 3, 2, CAM); rect(b, 26, 12, 2, 4, VERDE)
    rect(b, 26, 16, 2, 2, VERDE_D)                       # mano
    # piernas: jean con parche
    vgrad(b, 9, 20, 6, 9, JEAN, JEAN_D); vgrad(b, 17, 20, 6, 9, JEAN, JEAN_D)
    px(b, 14, 24, JEAN); px(b, 16, 27, JEAN)             # hueco entre piernas
    rect(b, 10, 24, 2, 2, JEAN); rect(b, 10, 24, 2, 1, (110, 122, 144))  # parche
    jiron(b, 9, 28, 6, JEAN_D); jiron(b, 17, 28, 6, JEAN_D)
    rect(b, 8, 29, 7, 2, (45, 48, 56)); rect(b, 16, 29, 7, 2, (45, 48, 56))  # zapatos
    rect(b, 8, 29, 7, 1, (60, 64, 74)); rect(b, 16, 29, 7, 1, (60, 64, 74))
    sombra_suelo(b, 7, 17)
    return b

# ============================== 2) CORREDOR ==============================
def corredor():
    b = nuevo()
    # cabeza: cara DIFERENTE (mas angulosa, sonrisa de cardio), pelo con picos
    vgrad(b, 11, 3, 10, 8, PIEL_L, PIEL)
    px(b, 11, 3, PIEL_L); px(b, 20, 3, PIEL)
    rect(b, 11, 2, 10, 2, (52, 40, 34))                  # pelo corto
    for xx, yy in ((11, 4), (13, 1), (15, 1), (17, 4), (19, 3)):
        px(b, xx, yy, (52, 40, 34))                      # picos de pelo
    ojo(b, 13, 6); ojo(b, 18, 6)
    px(b, 16, 7, PIEL_D)                                 # nariz
    rect(b, 13, 9, 6, 1, (120, 78, 56))                  # sonrisa apretada
    px(b, 13, 9, (240, 236, 226)); px(b, 19, 9, (240, 236, 226))  # dientes a los lados
    # cuello y torso: camisa deportiva naranja con franjas
    rect(b, 14, 11, 3, 1, PIEL_D)
    vgrad(b, 8, 12, 15, 9, NAR_L, NAR)
    rect(b, 8, 12, 1, 9, BLA); rect(b, 22, 12, 1, 9, BLA)     # franjas laterales blancas
    rect(b, 13, 12, 5, 1, NAR_D)                         # cuello
    rect(b, 8, 16, 15, 1, NAR_D)                         # dobles del pecho
    jiron(b, 8, 20, 15, NAR_D)                           # bajo de la camisa
    # brazos: uno flexionado con puno, otro en carrera
    rect(b, 6, 13, 3, 3, NAR)                            # manga
    rect(b, 6, 16, 2, 4, PIEL); rect(b, 5, 19, 2, 1, PIEL_D)  # antebrazo abajo
    rect(b, 22, 13, 3, 3, NAR)                           # manga
    rect(b, 24, 15, 2, 3, PIEL); rect(b, 25, 13, 2, 2, PIEL)  # brazo arriba
    rect(b, 25, 12, 2, 1, PIEL_D)                        # puno
    # short deportivo
    vgrad(b, 9, 21, 13, 6, (52, 58, 78), (36, 42, 58))
    rect(b, 9, 21, 13, 1, (64, 70, 90))
    rect(b, 9, 21, 1, 6, BLA); rect(b, 21, 21, 1, 6, BLA)     # franjas del short
    rect(b, 14, 24, 3, 3, (36, 42, 58))
    # pantorrillas + medias + zapatillas
    rect(b, 10, 27, 4, 2, PIEL); rect(b, 17, 27, 4, 2, PIEL)
    rect(b, 10, 28, 4, 1, BLA); rect(b, 17, 28, 4, 1, BLA)    # medias
    rect(b, 9, 29, 6, 2, BLA); rect(b, 16, 29, 6, 2, BLA)     # zapatillas
    rect(b, 9, 30, 6, 1, (150, 156, 166)); rect(b, 16, 30, 6, 1, (150, 156, 166))
    sombra_suelo(b, 8, 15)
    return b

# ============================== 3) JEFE ROSA ==============================
def rosa():
    b = nuevo()
    # cabeza cubierta de pelo rosa, solo la cara se ve
    rect(b, 11, 1, 11, 9, ROS)
    dith(b, 11, 1, 11, 9, ROS_D, 3, 2)                   # pelo con textura
    rect(b, 11, 1, 11, 1, ROS_L)                         # brillo pelo
    for yy in range(1, 10):                              # mechones verticales
        px(b, 12 + (yy * 5) % 9, yy, ROS_DD)
    rect(b, 13, 4, 6, 6, PIEL)                           # cara humana
    rect(b, 13, 3, 2, 1, (60, 40, 44)); rect(b, 17, 3, 2, 1, (60, 40, 44))  # cejas ENOJADAS
    rect(b, 14, 3, 1, 1, (60, 40, 44)); rect(b, 17, 4, 1, 1, (60, 40, 44))
    px(b, 14, 5, (192, 57, 43)); px(b, 18, 5, (192, 57, 43))  # ojos rojos NORMALES
    rect(b, 13, 7, 6, 2, (52, 26, 26))                   # boca abierta furiosa
    rect(b, 13, 7, 6, 1, (238, 238, 238))                # dientes
    px(b, 13, 8, (238, 238, 238)); px(b, 18, 8, (238, 238, 238))  # 2 colmillos
    px(b, 15, 6, PIEL_D)                                 # nariz
    # torso GRANDE peludo
    vgrad(b, 5, 10, 21, 11, ROS, ROS_D)
    dith(b, 5, 10, 21, 11, ROS_DD, 3, 1)
    for yy in range(10, 21):                             # pelos largos verticales
        px(b, 6 + (yy * 11) % 18, yy, ROS_L)
    rect(b, 13, 15, 6, 1, ROS_DD)                        # marca del pectoral
    rect(b, 5, 10, 21, 1, ROS_L)
    # brazos fuertes con katana AL REVES (hoja al suelo)
    vgrad(b, 2, 11, 3, 9, ROS_L, ROS_D)
    dith(b, 2, 11, 3, 9, ROS_D, 4, 3)
    rect(b, 2, 20, 3, 2, PIEL)                           # puno
    rect(b, 2, 22, 2, 2, MAD)                            # empuñadura (abajo)
    px(b, 1, 23, (216, 180, 90)); px(b, 4, 23, (216, 180, 90))  # tsuba
    vgrad(b, 1, 24, 2, 5, HOJA_L, HOJA_D)                # hoja apuntando al suelo
    px(b, 1, 24, (255, 255, 255)); px(b, 2, 26, (255, 255, 255))  # brillo
    vgrad(b, 27, 11, 3, 9, ROS_L, ROS_D)
    dith(b, 27, 11, 3, 9, ROS_D, 4, 1)
    rect(b, 27, 20, 3, 2, PIEL)
    rect(b, 28, 22, 2, 2, MAD)
    px(b, 27, 23, (216, 180, 90)); px(b, 30, 23, (216, 180, 90))
    vgrad(b, 29, 24, 2, 5, HOJA_L, HOJA_D)
    px(b, 29, 25, (255, 255, 255))
    # piernas musculosas peludas
    vgrad(b, 8, 21, 6, 8, ROS, ROS_D); vgrad(b, 18, 21, 6, 8, ROS, ROS_D)
    dith(b, 8, 21, 6, 8, ROS_DD, 3, 2); dith(b, 18, 21, 6, 8, ROS_DD, 3, 0)
    px(b, 11, 24, ROS_L); px(b, 21, 25, ROS_L)
    rect(b, 7, 29, 7, 2, (70, 62, 56)); rect(b, 17, 29, 7, 2, (70, 62, 56))
    rect(b, 7, 29, 7, 1, (92, 82, 72)); rect(b, 17, 29, 7, 1, (92, 82, 72))
    sombra_suelo(b, 5, 22)
    return b

# ============================== 4) MUSCULOSO ==============================
def musculoso():
    b = nuevo()
    # cabeza simple, cara "nah"
    vgrad(b, 12, 3, 9, 7, PIEL_L, PIEL)
    rect(b, 12, 2, 9, 2, (54, 42, 36))                   # pelo corto
    px(b, 12, 4, (54, 42, 36)); px(b, 20, 4, (54, 42, 36))
    px(b, 14, 6, (30, 26, 24)); px(b, 19, 6, (30, 26, 24))    # ojos punto simple
    rect(b, 14, 8, 5, 1, (120, 78, 56))                  # boca recta
    rect(b, 11, 6, 1, 3, PIEL_D); rect(b, 21, 6, 1, 3, PIEL_D)  # orejas
    # trapecios y cuello grueso
    rect(b, 11, 10, 11, 2, PIEL)
    rect(b, 9, 11, 3, 1, PIEL); rect(b, 21, 11, 3, 1, PIEL)
    # torso ENORME con musculosa blanca
    hgrad(b, 9, 12, 15, 9, BLA, BLA_D)
    rect(b, 12, 12, 9, 2, PIEL)                          # pectorales al aire? no: escote
    rect(b, 12, 12, 9, 1, PIEL_L)
    rect(b, 13, 15, 7, 1, BLA_D)                         # sombra bajo pectorales
    rect(b, 11, 12, 1, 9, BLA); rect(b, 21, 12, 1, 9, BLA_D)
    rect(b, 9, 20, 15, 1, (70, 64, 56))                  # cinturon
    px(b, 16, 20, (216, 180, 90)); px(b, 15, 20, (216, 180, 90))  # hebilla
    # brazos GIGANTES con biceps
    vgrad(b, 4, 11, 4, 5, PIEL_L, PIEL); oval(b, 6, 14, 2, 3, PIEL_L)
    px(b, 5, 13, PIEL_L)
    rect(b, 4, 16, 4, 4, PIEL); rect(b, 4, 20, 4, 2, PIEL_D)  # antebrazo + puno
    px(b, 5, 17, PIEL_D)                                 # vena
    vgrad(b, 24, 11, 4, 5, PIEL_L, PIEL); oval(b, 26, 14, 2, 3, PIEL)
    rect(b, 24, 16, 4, 4, PIEL); rect(b, 24, 20, 4, 2, PIEL_D)
    # piernas con pantalon corto
    vgrad(b, 9, 21, 6, 7, (80, 92, 114), (56, 66, 86)); vgrad(b, 17, 21, 6, 7, (80, 92, 114), (56, 66, 86))
    rect(b, 14, 24, 4, 3, (56, 66, 86))
    rect(b, 9, 28, 6, 1, PIEL_D); rect(b, 17, 28, 6, 1, PIEL_D)  # rodilla? no: borde
    rect(b, 8, 29, 7, 2, (40, 44, 54)); rect(b, 17, 29, 7, 2, (40, 44, 54))
    sombra_suelo(b, 6, 20)
    return b

# ============================== 5) NINO POSEIDO ==============================
def nino():
    b = nuevo()
    # cabeza GRANDE proporcional (es un nino), piel palida
    vgrad(b, 10, 5, 11, 9, (238, 222, 202), (210, 190, 170))
    rect(b, 10, 4, 11, 2, (44, 36, 34))                  # pelo messy
    for xx, yy in ((10, 6), (12, 3), (14, 3), (16, 3), (19, 6), (20, 5), (9, 5)):
        px(b, xx, yy, (44, 36, 34))
    ojo_oscuro(b, 12, 9); ojo_oscuro(b, 17, 9)           # ojos grandes oscuros con brillo
    rect(b, 14, 12, 3, 1, (150, 110, 100))               # boquita seria
    px(b, 15, 11, (196, 172, 150))                       # nariz
    # cuerpo pequeno con camiseta azul grisacea
    vgrad(b, 10, 14, 11, 7, AZ_L, AZ)
    rect(b, 14, 14, 3, 1, AZ_D)                          # cuello
    rect(b, 10, 17, 11, 1, AZ_D)                         # doblez
    # brazo izquierdo abajo, derecho ARRIBA agarrando el hilo
    rect(b, 8, 15, 2, 4, (238, 222, 202)); rect(b, 8, 19, 2, 1, (210, 190, 170))
    rect(b, 21, 13, 2, 2, (238, 222, 202))               # manito arriba
    # globo rojo con brillo y hilo
    oval(b, 25, 5, 4, 5, ROJO)
    oval(b, 24, 4, 2, 2, ROJO_L)
    px(b, 25, 10, ROJO_D); px(b, 25, 11, (90, 20, 20))   # nudo
    for yy in (11, 12, 13):                              # hilo ondulado
        px(b, 24 + (yy % 2), yy, (230, 220, 210))
    px(b, 22, 13, (230, 220, 210))
    # short oscuro + piernas cortas
    vgrad(b, 10, 21, 11, 4, (70, 64, 92), (52, 46, 70))
    rect(b, 11, 25, 3, 4, (238, 222, 202)); rect(b, 17, 25, 3, 4, (238, 222, 202))
    rect(b, 11, 29, 3, 1, (44, 36, 34)); rect(b, 17, 29, 3, 1, (44, 36, 34))
    rect(b, 10, 30, 5, 1, (52, 44, 40)); rect(b, 16, 30, 5, 1, (52, 44, 40))
    sombra_suelo(b, 9, 13)
    return b

# ============================== 6) ABUELITO ==============================
def abuelo():
    b = nuevo()
    # cabeza calva con pelo de los lados, bigote, encorvado
    vgrad(b, 12, 4, 9, 7, PIEL_L, PIEL)
    rect(b, 12, 3, 9, 1, PIEL_L)
    rect(b, 11, 6, 1, 3, GRIS_P); rect(b, 21, 6, 1, 3, GRIS_P)  # pelo de los lados
    rect(b, 12, 5, 2, 1, (150, 140, 130)); rect(b, 19, 5, 2, 1, (150, 140, 130))  # cejas
    rect(b, 14, 6, 1, 1, (60, 50, 46)); rect(b, 18, 6, 1, 1, (60, 50, 46))  # ojitos entornados
    rect(b, 13, 8, 7, 2, GRIS_P)                         # BIGOTE grande
    rect(b, 13, 8, 7, 1, (232, 232, 232))
    px(b, 16, 7, PIEL_D)                                 # nariz
    # joroba del abrigo + torso: abrigo mostaza abierto
    oval(b, 9, 12, 4, 3, MOST_D)
    vgrad(b, 7, 11, 17, 10, MOST_L, MOST)
    rect(b, 14, 11, 3, 10, (232, 226, 214))              # camisa interior
    rect(b, 14, 11, 1, 10, (204, 196, 184))
    for yy in (13, 16, 19):                              # botonadura
        px(b, 17, yy, (90, 70, 40))
    rect(b, 7, 11, 1, 10, MOST_L); rect(b, 23, 11, 1, 10, MOST_D)
    jiron(b, 7, 20, 17, MOST_D)
    # brazos: uno dentro del abrigo, otro con el baston
    rect(b, 5, 12, 3, 8, MOST); rect(b, 5, 12, 1, 8, MOST_L)
    rect(b, 6, 19, 2, 1, PIEL_D)                         # manita
    rect(b, 21, 13, 2, 2, PIEL)                          # mano del baston
    rect(b, 22, 14, 1, 1, PIEL_D)
    # baston de madera
    rect(b, 22, 15, 1, 16, (110, 74, 42))
    px(b, 22, 15, (140, 100, 60))
    rect(b, 21, 15, 3, 1, (140, 100, 60))                # puño del baston
    # piernas cortitas de viejito
    vgrad(b, 10, 21, 5, 7, (74, 68, 60), (54, 48, 42)); vgrad(b, 17, 21, 5, 7, (74, 68, 60), (54, 48, 42))
    rect(b, 15, 24, 2, 3, (54, 48, 42))
    rect(b, 9, 29, 6, 2, (60, 48, 36)); rect(b, 16, 29, 6, 2, (60, 48, 36))  # zapatos
    rect(b, 9, 29, 6, 1, (80, 64, 48)); rect(b, 16, 29, 6, 1, (80, 64, 48))
    sombra_suelo(b, 8, 16)
    return b

# ============================== 7) DIEDERZEIT ==============================
def diederzeit():
    b = nuevo()
    # cabeza de mineral con FACETAS (nada medieval)
    rect(b, 11, 3, 11, 7, MIN)
    hgrad(b, 11, 3, 11, 3, MIN_L, MIN)                   # faceta superior clara
    rect(b, 11, 3, 11, 1, MIN_L)
    rect(b, 19, 3, 3, 7, MIN_D); rect(b, 11, 9, 11, 1, MIN_D)
    px(b, 11, 3, MIN_L); px(b, 21, 9, MIN_DD)
    rect(b, 13, 6, 2, 1, ZEIT); rect(b, 18, 6, 2, 1, ZEIT)     # ojos-veta cian
    px(b, 13, 6, ZEIT_L); px(b, 18, 6, ZEIT_L)                 # nucleo brillante
    # torso angular con placas y VETA ZEIT central
    rect(b, 7, 10, 18, 11, MIN)
    hgrad(b, 7, 10, 9, 11, MIN_L, MIN); hgrad(b, 16, 10, 9, 11, MIN, MIN_D)
    rect(b, 7, 10, 18, 1, MIN_L)
    rect(b, 12, 14, 7, 1, MIN_DD); rect(b, 12, 18, 7, 1, MIN_DD)  # placas
    # veta zeit en zigzag por el pecho
    for xx, yy in ((15, 10), (15, 11), (16, 12), (15, 13), (15, 14), (16, 15), (16, 16), (15, 17), (15, 18), (15, 19), (15, 20)):
        px(b, xx, yy, ZEIT)
    px(b, 15, 11, ZEIT_L); px(b, 16, 16, ZEIT_L)
    px(b, 13, 12, ZEIT_D); px(b, 19, 13, ZEIT_D)         # ramas de la veta
    # hombros-bloque con veta
    rect(b, 4, 10, 4, 4, MIN_D); rect(b, 24, 10, 4, 4, MIN_D)
    rect(b, 4, 10, 4, 1, MIN); rect(b, 24, 10, 4, 1, MIN)
    px(b, 5, 11, ZEIT_D); px(b, 27, 12, ZEIT_D)
    # brazos de mineral
    vgrad(b, 4, 14, 3, 7, MIN, MIN_D); vgrad(b, 25, 14, 3, 7, MIN, MIN_D)
    rect(b, 4, 21, 3, 2, MIN_DD); rect(b, 25, 21, 3, 2, MIN_DD)  # puños-bloque
    # piernas gruesas facetadas
    vgrad(b, 9, 21, 6, 8, MIN, MIN_DD); vgrad(b, 17, 21, 6, 8, MIN, MIN_DD)
    rect(b, 10, 24, 2, 1, MIN_L); rect(b, 19, 26, 2, 1, MIN_L)   # brillos de faceta
    px(b, 12, 27, ZEIT_D); px(b, 19, 23, ZEIT_D)                 # vetas chiquitas
    rect(b, 8, 29, 8, 2, MIN_DD); rect(b, 16, 29, 8, 2, MIN_DD)  # pies-bloque
    rect(b, 8, 29, 8, 1, MIN_D); rect(b, 16, 29, 8, 1, MIN_D)
    # esquirlas flotando (es mineral vivo)
    rect(b, 1, 16, 2, 2, MIN); px(b, 1, 16, MIN_L)
    rect(b, 29, 18, 2, 2, MIN_D)
    sombra_suelo(b, 7, 18)
    return b

# ============================================================ generar
MONSTRUOS = [("zombi", zombi), ("corredor", corredor), ("rosa", rosa),
             ("musculoso", musculoso), ("nino", nino), ("abuelo", abuelo),
             ("diederzeit", diederzeit)]

if __name__ == "__main__":
    hoja = nuevo(); ESC = 8; OW = 12
    for idx, (nombre, fn) in enumerate(MONSTRUOS):
        b = fn(); contorno(b)
        open(RUTA + f"modelo_base_{nombre}.png", "wb").write(png(32, 32, b))
        ox, oy = (idx % 4) * 32 * ESC, (idx // 4) * 40 * ESC
        for y in range(32):
            for x in range(32):
                i = (y * 32 + x) * 4
                c = b[i:i + 4]
                for dy in range(ESC):
                    for dx in range(ESC):
                        di = ((oy + y * ESC + dy) * (OW * 32 * ESC) + (ox + x * ESC + dx)) * 4
                        hoja[di:di + 4] = c
        print("OK:", nombre)
    open(RUTA + "modelo_base_hoja_x8.png", "wb").write(png(OW * 32 * ESC, 40 * ESC * 2, hoja))
    print("HOJA OK")
