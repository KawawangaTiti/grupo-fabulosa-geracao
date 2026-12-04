#!/usr/bin/env python3
"""Limpa o fundo cinza do logo FG e exporta PNGs transparentes em condicoes."""
from PIL import Image, ImageDraw

SRC = "/Users/allanismaeasequia/Downloads/WhatsApp Image 2026-12-04 at 3.16.36 PM.jpeg"
OUT_DIR = "/Users/allanismaeasequia/Desktop/GRUPO-FABULOSA-GERACAO/assets/logo"

SENTINEL = (255, 0, 255)  # cor que nao existe no logo
THRESH = 50               # tolerancia p/ variacao de JPEG no cinza

img = Image.open(SRC).convert("RGB")
w, h = img.size

# Flood fill a partir dos 4 cantos -> so apanha o fundo contiguo,
# nunca os brancos presos dentro das letras (bloqueados pelo teal).
work = img.copy()
for seed in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
    ImageDraw.floodfill(work, seed, SENTINEL, thresh=THRESH)

# Constroi alpha: onde ficou sentinel -> transparente
rgba = img.convert("RGBA")
px_work = work.load()
px_out = rgba.load()
cleared = 0
for y in range(h):
    for x in range(w):
        if px_work[x, y] == SENTINEL:
            r, g, b, _ = px_out[x, y]
            px_out[x, y] = (r, g, b, 0)
            cleared += 1

# Recorta margens transparentes
bbox = rgba.getbbox()
trimmed = rgba.crop(bbox)

# 1) Logo completo (escudo + texto)
full_path = f"{OUT_DIR}/fabulosa-geracao-logo.png"
trimmed.save(full_path)

# 2) Versao so-escudo (parte de cima, p/ header/favicon) - heuristica:
#    o texto comeca ~63% da altura do logo recortado; cortamos acima disso.
tw, th = trimmed.size
shield = trimmed.crop((0, 0, tw, int(th * 0.69)))
shield = shield.crop(shield.getbbox())
shield_path = f"{OUT_DIR}/fabulosa-geracao-simbolo.png"
shield.save(shield_path)

# 3) Favicon quadrado 512 a partir do simbolo
sq = shield.copy()
side = max(sq.size)
canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
canvas.paste(sq, ((side - sq.size[0]) // 2, (side - sq.size[1]) // 2), sq)
canvas.resize((512, 512)).save(f"{OUT_DIR}/favicon-512.png")

print(f"origem: {w}x{h}")
print(f"pixeis limpos (fundo): {cleared:,}")
print(f"logo completo: {trimmed.size[0]}x{trimmed.size[1]} -> {full_path}")
print(f"simbolo: {shield.size[0]}x{shield.size[1]} -> {shield_path}")
print("favicon-512.png gerado")
