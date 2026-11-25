"""Renderiza as pranchas do sobrado em PNG, para uso nos slides.

Saída: prototipos/obra/obra-planta-terreo.png, obra-planta-superior.png,
       obra-corte-aa.png, obra-implantacao.png
"""
from pathlib import Path

import pymupdf

aqui = Path(__file__).parent
raiz = aqui.parent.parent / "pranchas"

PRANCHAS = {
    "obra-planta-terreo": "planta baixa - terreo.pdf",
    "obra-planta-superior": "planta baixa - superior.pdf",
    "obra-corte-aa": "corte aa.pdf",
    "obra-implantacao": "implantação.pdf",
}

for saida, nome in PRANCHAS.items():
    arq = raiz / nome
    pag = pymupdf.open(arq)[0]
    pix = pag.get_pixmap(dpi=200, alpha=False)
    destino = aqui / f"{saida}.png"
    pix.save(destino)
    print(saida, pix.width, "x", pix.height)
