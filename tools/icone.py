"""Icone di Contapersone Sbarchi: tre fasce (blu, magenta, giallo) con tacche di conteggio.

Uso:  python3 tools/icone.py www/icons      -> icone dell'app web (Android e iPhone)
"""
import os
import sys
from PIL import Image, ImageDraw

SFONDO = (11, 15, 20)
COLORI = [(47, 123, 255), (240, 56, 111), (255, 194, 26)]


def disegna(lato, area, fondo):
    """Disegna le tre fasce in un quadrato di `lato` px; `area` = frazione occupata (0-1)."""
    S = lato * 4
    im = Image.new('RGBA', (S, S), fondo)
    d = ImageDraw.Draw(im)
    m = int(S * (0.5 - area / 2))
    w = S - 2 * m
    h = w * 0.27
    g = (w - 3 * h) / 2
    for i, c in enumerate(COLORI):
        y = m + i * (h + g)
        d.rounded_rectangle([m, y, m + w, y + h], radius=h * 0.28, fill=c)
        tx = m + w * 0.12
        ink = (255, 255, 255) if i < 2 else (29, 21, 0)
        for k in range(4):
            x = tx + k * w * 0.075
            d.rounded_rectangle([x, y + h * 0.22, x + w * 0.03, y + h * 0.78], radius=w * 0.015, fill=ink)
        d.line([tx - w * 0.03, y + h * 0.72, tx + w * 0.27, y + h * 0.28], fill=ink, width=int(w * 0.03))
    return im.resize((lato, lato), Image.LANCZOS)


def icone_web(cartella):
    os.makedirs(cartella, exist_ok=True)
    pieno = SFONDO + (255,)
    disegna(192, 0.78, pieno).convert('RGB').save(os.path.join(cartella, 'icon-192.png'))
    disegna(512, 0.78, pieno).convert('RGB').save(os.path.join(cartella, 'icon-512.png'))
    disegna(512, 0.62, pieno).convert('RGB').save(os.path.join(cartella, 'icon-maskable-512.png'))
    disegna(180, 0.74, pieno).convert('RGB').save(os.path.join(cartella, 'apple-touch-icon.png'))


if __name__ == '__main__':
    icone_web(sys.argv[1] if len(sys.argv) > 1 else 'www/icons')
    print('Icone web create')
