#!/usr/bin/env python3
"""Quita el fondo liso de la foto de una zapatilla y la deja en WebP transparente.

Uso: python3 quitar_fondo.py entrada.(png|jpg|webp) salida.webp [tolerancia]

Funciona con fotos de producto sobre fondo claro y uniforme (blanco o gris muy
claro): elimina todo el fondo conectado con los bordes de la imagen cuyo color se
parezca al de las esquinas, suaviza el borde, recorta al contenido y limita el
lado mayor a 720 px. Si la foto no tiene fondo liso, avisa y no la toca.
"""
import sys
from collections import deque

import numpy as np
from PIL import Image, ImageFilter


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    src, dst = sys.argv[1], sys.argv[2]
    tol = float(sys.argv[3]) if len(sys.argv) > 3 else 28.0

    im = Image.open(src).convert("RGB")
    a = np.asarray(im).astype(np.int16)
    h, w, _ = a.shape

    corners = np.array([a[0, 0], a[0, w - 1], a[h - 1, 0], a[h - 1, w - 1]])
    bg = np.median(corners, axis=0)
    if corners.std(axis=0).max() > 18 or bg.min() < 200:
        print("AVISO: el fondo no es liso y claro; se deja la imagen sin tocar.")
        im.save(dst, "WEBP", quality=88)
        return

    dist = np.sqrt(((a - bg) ** 2).sum(axis=2))
    near = dist < tol
    mask = np.zeros((h, w), bool)
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if near[y, x] and not mask[y, x]:
                mask[y, x] = True
                q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if near[y, x] and not mask[y, x]:
                mask[y, x] = True
                q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w and near[ny, nx] and not mask[ny, nx]:
                mask[ny, nx] = True
                q.append((ny, nx))

    alpha = Image.fromarray(np.where(mask, 0, 255).astype(np.uint8))
    alpha = alpha.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    out = im.convert("RGBA")
    out.putalpha(alpha)
    bbox = alpha.point(lambda v: 255 if v > 8 else 0).getbbox()
    if bbox:
        out = out.crop(bbox)
    out.thumbnail((720, 720))
    out.save(dst, "WEBP", quality=88)
    print(f"OK {dst} {out.size}")


if __name__ == "__main__":
    main()
