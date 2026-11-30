#!/usr/bin/env python3
"""Huddle-vraag-story: zwart vlak, grijze label, vette witte vraag, antwoord eronder (1080x1920, Inter).
Gebruik: from huddle_story import maak_story; maak_story(VRAAG, ANTWOORD, pad) -> y onder laatste regel (moet < 1750).
Lege regel in ANTWOORD (\\n\\n) = nieuwe alinea."""
from PIL import Image, ImageDraw, ImageFont

F = "/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf"
LABEL = "Een veelgestelde vraag de laatste tijd in de Project Vermogen community"
W, H = 1080, 1920


def font(size, w):
    f = ImageFont.truetype(F, size)
    try:
        f.set_variation_by_axes([32, w])
    except Exception:
        pass
    return f


def wrap(d, text, f, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split(" "):
            t = (cur + " " + w).strip()
            if d.textlength(t, font=f) <= maxw:
                cur = t
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def maak_story(vraag, antwoord, pad):
    im = Image.new("RGB", (W, H), "black")
    d = ImageDraw.Draw(im)
    x, y = 96, 360
    lf = font(34, 500)
    for l in wrap(d, LABEL, lf, W - 2 * x):
        d.text((x, y), l, font=lf, fill=(170, 170, 170)); y += 46
    y += 64
    ft = font(72, 700)
    for l in wrap(d, vraag, ft, W - 2 * x):
        d.text((x, y), l, font=ft, fill="white"); y += 90
    y += 60
    fb = font(44, 400)
    for l in wrap(d, antwoord, fb, W - 2 * x):
        if l == "":
            y += 36; continue
        d.text((x, y), l, font=fb, fill=(235, 235, 235)); y += 62
    im.save(pad)
    return y
