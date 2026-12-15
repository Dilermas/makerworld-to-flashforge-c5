#!/usr/bin/env python3
"""Gera os icones da extensao: icone do Flash Studio em cima, "3MF -> cubo" embaixo.

    python3 tools/gerar_icone.py [pasta_de_saida]

Precisa do Flash Studio instalado (o icone vem de dentro dele) e do Pillow.
"""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

ICNS = '/Applications/Flash Studio.app/Contents/Resources/Icon.icns'
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'icons')
tmp = tempfile.mkdtemp()
png = os.path.join(tmp, 'marca.png')
subprocess.run(['sips', '-s', 'format', 'png', ICNS, '--out', png], capture_output=True)
mark = Image.open(png).convert('RGBA')
mark = mark.crop(mark.getbbox())

N = 1024
img = Image.new('RGBA', (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
d.rounded_rectangle([0, 0, N - 1, N - 1], radius=200, fill=(16, 20, 18, 255))
H = 470
m = mark.resize((int(mark.width * H / mark.height), H), Image.LANCZOS)
img.alpha_composite(m, ((N - m.width) // 2, 70))

F = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
big = ImageFont.truetype(F, 168); small = ImageFont.truetype(F, 82)
y0 = 610; fx = 50; fw = 230; fh = 290; c = 70; W = (255, 255, 255, 255)
d.polygon([(fx, y0), (fx + fw - c, y0), (fx + fw, y0 + c), (fx + fw, y0 + fh), (fx, y0 + fh)], fill=W)
d.polygon([(fx + fw - c, y0), (fx + fw, y0 + c), (fx + fw - c, y0 + c)], fill=(150, 150, 150, 255))
d.text((fx + fw / 2, y0 + fh - 70), '3MF', font=small, fill=(0, 0, 0, 255), anchor='mm')
ay = y0 + fh / 2
d.line([(305, ay), (405, ay)], fill=W, width=44); d.polygon([(390, ay - 75), (480, ay), (390, ay + 75)], fill=W)
import math
cx, cy, R = 738, ay, 150
P = [(cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a))) for a in (-90, -30, 30, 90, 150, 210)]
d.line(P + [P[0]], fill=W, width=34, joint='curve')
for q in (P[1], P[3], P[5]):
    d.line([(cx, cy), q], fill=W, width=34)
for q in P + [(cx, cy)]:
    d.ellipse([q[0] - 17, q[1] - 17, q[0] + 17, q[1] + 17], fill=W)

os.makedirs(out, exist_ok=True)
for s in (16, 32, 48, 128):
    img.resize((s, s), Image.LANCZOS).save(os.path.join(out, f'icon{s}.png'))
if len(sys.argv) > 2:
    img.save(sys.argv[2])
print('icones em', os.path.abspath(out))
