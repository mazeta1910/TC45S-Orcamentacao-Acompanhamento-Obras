"""Recorta e confere as vistas 3D do sobrado."""
from pathlib import Path

from PIL import Image

aqui = Path(__file__).parent
for nome in ("sobrado-3d.png", "sobrado-3d-diagonal.png", "sobrado-3d-frente.png", "sobrado-3d-aerea.png"):
    arq = aqui / nome
    if not arq.exists():
        continue
    im = Image.open(arq)
    caixa = im.split()[-1].getbbox()
    m = 24
    caixa = (max(caixa[0] - m, 0), max(caixa[1] - m, 0),
             min(caixa[2] + m, im.width), min(caixa[3] + m, im.height))
    im.crop(caixa).save(arq)
    print(nome, im.crop(caixa).size)
