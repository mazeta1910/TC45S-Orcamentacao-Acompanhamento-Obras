"""Gera a figura do índice de digitalização com a linha da construção destacada.

Lê overleaf/figuras/indice-digitalizacao.png, localiza a moldura preta que
existe em volta da linha "Construção" e devolve tudo o mais esmaecido,
mantendo essa linha em cores originais.
Saída: prototipos/diagramas/indice-construcao.png
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance

AQUI = Path(__file__).parent
SRC = AQUI.parent.parent / "overleaf" / "figuras" / "indice-digitalizacao.png"

im = Image.open(SRC).convert("RGB")
w, h = im.size
a = np.asarray(im).astype(int)
escuro = a.sum(axis=2) < 260

# 1) linhas horizontais longas (bordas da moldura da linha em destaque)
comprimento = escuro.sum(axis=1)
longas = [y for y in range(h) if comprimento[y] > w * 0.6]
print("linhas longas:", longas)

# agrupa em faixas
faixas = []
for y in longas:
    if faixas and y - faixas[-1][-1] <= 2:
        faixas[-1].append(y)
    else:
        faixas.append([y])
bordas = [int(np.mean(f)) for f in faixas]
print("bordas horizontais:", bordas)

# 2) a moldura da linha é o par de bordas consecutivas mais próximo (~40 px)
pares = [(bordas[i], bordas[i + 1]) for i in range(len(bordas) - 1)]
topo, base = min(pares, key=lambda p: p[1] - p[0])
print("topo, base:", topo, base, "altura:", base - topo)

# 3) extensão horizontal da borda superior
linha = escuro[topo:topo + 3].any(axis=0)
xs = np.where(linha)[0]
esq, dir_ = int(xs.min()), int(xs.max())
print("esq, dir:", esq, dir_)

# 4) imagem esmaecida
clara = ImageEnhance.Color(im).enhance(0.15)
clara = ImageEnhance.Brightness(clara).enhance(1.35)
clara = ImageEnhance.Contrast(clara).enhance(0.6)
clara = Image.blend(clara, Image.new("RGB", im.size, "white"), 0.55)

# 5) devolve a faixa da construção, com uma margem para incluir o rótulo à esquerda
margem = 6
esq_faixa = 0        # inclui o rótulo "Construção"
corte = (esq_faixa, topo - margem, dir_ + margem + 1, base + margem + 1)
clara.paste(im.crop(corte), corte[:2])

clara.save(AQUI / "indice-construcao.png")
print("salvo: indice-construcao.png", clara.size)
