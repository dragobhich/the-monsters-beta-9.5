# -*- coding: utf-8 -*-
# MODELOS BASE 32x32 PARADOS Y SERIOS - para que Claude los anime
# Dictado del Jefe: zombi encorvado cara normal, corredor con camisa deportiva,
# rosa peludo con katanas al reves y ojos rojos NORMALES, musculoso cara simple,
# nino y abuelo como los concibio DeepSeek, diederzeit mineral zeit NO medieval.
import zlib, struct, os

RUTA = "/workspace/github__dragobhich__the-monsters-beta-9.5/sprites/"
os.makedirs(RUTA, exist_ok=True)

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

def disco(b, cx, cy, r, c):
    for j in range(cy - r, cy + r + 1):
        for i in range(cx - r, cx + r + 1):
            if (i - cx) ** 2 + (j - cy) ** 2 <= r * r:
                px(b, i, j, c)

def contorno(b):
    K = (18, 20, 16, 255)
    orig = bytes(b)
    for y in range(32):
        for x in range(32):
            i = (y * 32 + x) * 4
            if orig[i + 3] == 0:
                for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                    xx, yy = x + dx, y + dy
                    if 0 <= xx < 32 and 0 <= yy < 32:
                        j = (yy * 32 + xx) * 4
                        if orig[j + 3] != 0:
                            px(b, x, y, K[:3])
                            break

# ---------------- paletas ----------------
VERDE, VERDE_O = (143, 188, 106), (106, 143, 74)
PIEL, PIEL_O = (241, 194, 125), (205, 158, 96)
PALIDO = (228, 210, 186)
K = (18, 20, 16)

# ---------------- 1) ZOMBI: encorvado, cara de persona normal ----------------
def zombi():
    b = nuevo()
    rect(b, 12, 11, 10, 3, VERDE)                    # joroba encorvada (primero, queda detrás)
    rect(b, 12, 5, 8, 8, VERDE)                      # cabeza medio encorvada (adelante y abajo)
    px(b, 14, 8, K[:3]); px(b, 18, 8, K[:3])         # ojos: puntos simples, cara común
    rect(b, 15, 10, 3, 1, VERDE_O)                   # boca recta, nada de caricatura
    rect(b, 11, 13, 11, 10, (122, 128, 120))         # camisa elegida por nosotros: gris ROTA (media)
    rect(b, 12, 12, 3, 3, VERDE)                     # hombro con la camisa caída
    px(b, 14, 15, (168, 58, 42)); px(b, 18, 17, (168, 58, 42)); px(b, 13, 19, (168, 58, 42))  # manchas
    rect(b, 11, 21, 11, 2, (100, 106, 98))          # bajo de la camisa roto (irregular)
    rect(b, 9, 14, 2, 8, VERDE_O); rect(b, 22, 13, 2, 4, VERDE); rect(b, 23, 17, 4, 2, VERDE)  # brazos: uno colgado, otro adelante
    rect(b, 12, 23, 4, 8, (74, 85, 104)); rect(b, 17, 23, 4, 8, (74, 85, 104))                 # pantalón
    rect(b, 13, 26, 2, 2, (94, 105, 124))            # parche
    rect(b, 11, 30, 5, 2, (40, 44, 52)); rect(b, 17, 30, 5, 2, (40, 44, 52))                   # pies
    return b

# ---------------- 2) CORREDOR: camisa deportiva, cara distinta ----------------
def corredor():
    b = nuevo()
    rect(b, 13, 3, 7, 8, PIEL)
    rect(b, 12, 3, 9, 2, (46, 38, 32)); rect(b, 12, 4, 2, 4, (46, 38, 32)); rect(b, 19, 4, 2, 3, (46, 38, 32))  # pelo corto moderno
    rect(b, 15, 7, 1, 1, K[:3]); rect(b, 18, 7, 1, 1, K[:3])     # ojos firmes
    rect(b, 16, 9, 2, 1, PIEL_O)                                  # boca seria
    rect(b, 11, 11, 11, 9, (255, 107, 53))                        # camisa deportiva naranja
    rect(b, 13, 11, 1, 9, (245, 245, 245)); rect(b, 19, 11, 1, 9, (245, 245, 245))  # franjas blancas
    rect(b, 11, 19, 11, 1, (216, 84, 38))                         # dobladillo
    rect(b, 9, 12, 2, 8, PIEL); rect(b, 22, 12, 2, 8, PIEL)       # brazos de corredor
    rect(b, 9, 18, 2, 2, (245, 245, 245)); rect(b, 22, 18, 2, 2, (245, 245, 245))  # muñequeras
    rect(b, 11, 20, 11, 4, (34, 38, 46))                          # short
    rect(b, 12, 24, 3, 5, PIEL); rect(b, 18, 24, 3, 5, PIEL)      # pantorrillas
    rect(b, 11, 29, 5, 2, (238, 238, 238)); rect(b, 17, 29, 5, 2, (238, 238, 238))  # zapatillas
    px(b, 12, 29, (255, 107, 53)); px(b, 18, 29, (255, 107, 53))  # detalle de zapatilla
    return b

# ---------------- 3) JEFE ROSA: peludo, katanas al revés, ojos rojos NORMALES ----------------
def rosa():
    b = nuevo()
    ROSA_C, ROSA_O = (217, 95, 159), (176, 62, 120)
    rect(b, 12, 2, 9, 9, ROSA_C)                                  # cabeza cubierta de pelo rosa
    for xx, yy in ((13, 3), (19, 4), (13, 8), (20, 7), (17, 2), (12, 5)):
        px(b, xx, yy, ROSA_O)                                     # textura de pelo
    rect(b, 14, 4, 5, 6, PIEL)                                    # cara humana visible
    rect(b, 14, 5, 2, 1, K[:3]); rect(b, 17, 5, 2, 1, K[:3])      # cejas enojadas
    px(b, 15, 6, (192, 57, 43)); px(b, 17, 6, (192, 57, 43))      # ojos rojos NORMALES (pupila chica)
    rect(b, 14, 8, 5, 2, (30, 24, 22))                            # boca abierta
    rect(b, 14, 8, 5, 1, (238, 238, 238))                         # dientes
    px(b, 14, 9, (238, 238, 238)); px(b, 18, 9, (238, 238, 238))  # los 2 colmillos
    rect(b, 7, 10, 18, 12, ROSA_C)                                # torso GRANDE peludo
    for xx, yy in ((9, 11), (13, 13), (18, 12), (22, 15), (10, 17), (16, 19), (21, 19), (8, 14), (19, 17), (14, 15)):
        px(b, xx, yy, ROSA_O)                                     # pelos del torso
    rect(b, 12, 15, 8, 1, ROSA_O)                                 # marca del pectoral
    rect(b, 4, 11, 3, 10, ROSA_C); rect(b, 25, 11, 3, 10, ROSA_C) # brazos fuertes
    px(b, 5, 14, ROSA_O); px(b, 26, 14, ROSA_O); px(b, 5, 17, ROSA_O); px(b, 26, 17, ROSA_O)
    rect(b, 4, 21, 3, 2, PIEL); rect(b, 25, 21, 3, 2, PIEL)       # puños
    rect(b, 4, 23, 2, 3, (60, 50, 42)); rect(b, 26, 23, 2, 3, (60, 50, 42))      # empuñadura al REVÉS (abajo)
    rect(b, 3, 25, 2, 4, (222, 227, 237)); rect(b, 27, 25, 2, 4, (222, 227, 237)) # hojas apuntando al suelo
    px(b, 2, 28, (222, 227, 237)); px(b, 3, 28, (222, 227, 237)); px(b, 29, 28, (222, 227, 237)); px(b, 28, 28, (222, 227, 237))
    rect(b, 9, 22, 5, 8, ROSA_C); rect(b, 18, 22, 5, 8, ROSA_C)   # piernas musculosas peludas
    for xx, yy in ((10, 24), (13, 26), (19, 24), (22, 26), (11, 28), (20, 28)):
        px(b, xx, yy, ROSA_O)
    rect(b, 8, 29, 6, 2, (70, 62, 56)); rect(b, 18, 29, 6, 2, (70, 62, 56))       # pies
    return b

# ---------------- 4) MUSCULOSO: fortachón, cara simple ----------------
def musculoso():
    b = nuevo()
    rect(b, 13, 3, 7, 6, PIEL)
    rect(b, 13, 3, 7, 1, (58, 44, 30))                            # pelada con entrada (cara "nah")
    px(b, 15, 6, K[:3]); px(b, 18, 6, K[:3])                      # ojos
    rect(b, 16, 8, 2, 1, PIEL_O)                                  # boca plana
    rect(b, 14, 9, 5, 1, PIEL)                                    # cuello grueso
    rect(b, 9, 10, 15, 10, (232, 232, 232))                       # musculosa blanca
    rect(b, 12, 13, 9, 1, (198, 198, 198)); rect(b, 12, 16, 9, 1, (198, 198, 198))  # marcas de abdominal
    rect(b, 5, 10, 4, 12, PIEL); rect(b, 24, 10, 4, 12, PIEL)     # brazos enormes
    rect(b, 5, 13, 4, 1, PIEL_O); rect(b, 24, 13, 4, 1, PIEL_O)   # definición
    rect(b, 5, 22, 4, 3, PIEL); rect(b, 24, 22, 4, 3, PIEL)       # puños
    rect(b, 11, 20, 11, 9, (61, 74, 92))                          # pantalón
    rect(b, 10, 29, 5, 2, (30, 33, 40)); rect(b, 18, 29, 5, 2, (30, 33, 40))  # botas
    return b

# ---------------- 5) NIÑO POSEÍDO: como lo concibió DeepSeek, con su globo ----------------
def nino():
    b = nuevo()
    disco(b, 24, 5, 3, (198, 40, 40)); px(b, 24, 2, (150, 26, 26))   # globo rojo
    rect(b, 24, 8, 1, 6, (120, 120, 120))                            # piolín
    rect(b, 12, 6, 7, 7, PALIDO)                                     # cara pálida (poseído)
    rect(b, 12, 6, 7, 3, (24, 22, 28)); rect(b, 12, 8, 2, 3, (24, 22, 28)); rect(b, 19, 8, 1, 2, (24, 22, 28))  # pelo negro
    rect(b, 14, 10, 1, 2, K[:3]); rect(b, 18, 10, 1, 2, K[:3])       # ojos oscuros alargados
    rect(b, 15, 13, 3, 1, (150, 130, 120))                           # boca quieta
    rect(b, 12, 14, 7, 7, (90, 96, 108))                             # ropita gris
    rect(b, 10, 15, 2, 5, PALIDO); rect(b, 19, 15, 2, 3, PALIDO)     # brazos (uno suelta el piolín)
    rect(b, 12, 21, 7, 3, (74, 58, 92))                              # short
    rect(b, 13, 24, 2, 5, PALIDO); rect(b, 17, 24, 2, 5, PALIDO)     # piernitas
    rect(b, 12, 29, 3, 2, (40, 40, 46)); rect(b, 17, 29, 3, 2, (40, 40, 46))  # zapatitos
    return b

# ---------------- 6) ABUELO: como lo concibió DeepSeek, con bastón ----------------
def abuelo():
    b = nuevo()
    rect(b, 13, 4, 7, 7, PIEL)
    rect(b, 13, 4, 2, 2, (176, 176, 176)); rect(b, 20, 4, 1, 2, (176, 176, 176))  # entradas grises
    px(b, 15, 7, K[:3]); px(b, 18, 7, K[:3])                       # ojos serenos
    rect(b, 15, 9, 4, 1, (176, 176, 176))                          # bigote gris
    rect(b, 10, 11, 12, 11, (138, 109, 59))                        # abrigo mostaza
    rect(b, 9, 12, 2, 5, (117, 92, 50))                            # joroba del abuelo
    rect(b, 15, 11, 2, 11, (117, 92, 50))                          # abrigo abierto
    rect(b, 10, 15, 2, 3, PIEL); rect(b, 20, 14, 2, 2, PIEL)       # manos (una en el bastón)
    rect(b, 22, 12, 1, 18, (107, 74, 42))                          # bastón
    rect(b, 20, 12, 3, 1, (107, 74, 42))                           # puño del bastón
    rect(b, 11, 22, 10, 7, (85, 85, 85))                           # pantalón
    rect(b, 10, 29, 5, 2, (46, 40, 36)); rect(b, 16, 29, 5, 2, (46, 40, 36))  # zapatos
    return b

# ---------------- 7) DIEDERZEIT: mineral zeit, NADA medieval ----------------
def diederzeit():
    b = nuevo()
    MIN, MIN_L, MIN_O = (107, 127, 149), (159, 180, 200), (70, 88, 107)
    CIAN = (89, 216, 230)
    rect(b, 12, 3, 9, 7, MIN)                                      # cabeza cristal
    rect(b, 13, 3, 3, 2, MIN_L); rect(b, 19, 4, 2, 2, MIN_L)       # facetas
    rect(b, 14, 6, 1, 2, CIAN); rect(b, 18, 6, 1, 2, CIAN)         # ojos zeit brillando
    rect(b, 9, 10, 14, 12, MIN)                                    # torso de bloques
    rect(b, 10, 11, 4, 3, MIN_L); rect(b, 18, 14, 4, 3, MIN_L); rect(b, 11, 18, 3, 2, MIN_O)  # facetas
    rect(b, 13, 12, 1, 8, CIAN); px(b, 16, 15, CIAN); px(b, 19, 12, CIAN)  # vetas de zeit
    rect(b, 6, 10, 3, 4, MIN_L); rect(b, 23, 10, 3, 4, MIN_L)      # hombros cristal (sin coronas ni capas)
    rect(b, 6, 14, 3, 9, MIN); rect(b, 23, 14, 3, 9, MIN)          # brazos
    px(b, 7, 17, MIN_O); px(b, 25, 16, MIN_O)
    rect(b, 10, 22, 5, 8, MIN); rect(b, 17, 22, 5, 8, MIN)         # piernas bloque
    rect(b, 11, 24, 1, 2, CIAN); px(b, 20, 26, CIAN)               # veta en la pierna
    rect(b, 9, 29, 6, 2, MIN_O); rect(b, 17, 29, 6, 2, MIN_O)      # pies macizos
    return b

# ---------------- generar ----------------
sprites = [("zombi", zombi()), ("corredor", corredor()), ("rosa", rosa()),
           ("musculoso", musculoso()), ("nino", nino()), ("abuelo", abuelo()),
           ("diederzeit", diederzeit())]

for nombre, b in sprites:
    contorno(b)
    with open(RUTA + "modelo_base_" + nombre + ".png", "wb") as f:
        f.write(png(32, 32, b))

# hoja grande x8: 7 sprites + separaciones
S = 8
w = 7 * 32 * S + 8 * 4
h = 32 * S + 8
hoja = bytearray([0, 0, 0, 0] * (w * h))
def pega(dst, src, ox, oy, sc):
    for y in range(32):
        for x in range(32):
            i = (y * 32 + x) * 4
            if src[i + 3]:
                for dy in range(sc):
                    for dx in range(sc):
                        xx, yy = ox + x * sc + dx, oy + y * sc + dy
                        j = (yy * w + xx) * 4
                        dst[j:j + 4] = src[i:i + 4]
ox = 8
for nombre, b in sprites:
    pega(hoja, bytes(b), ox, 8, S)
    ox += 32 * S + 4
with open(RUTA + "modelo_base_hoja_x8.png", "wb") as f:
    f.write(png(w, h, hoja))

print("OK:", ", ".join(n for n, _ in sprites))
