"""Rendimento médio do trabalho dos ocupados com nível superior completo por porte de município.

Fonte: IBGE, Censo Demográfico 2022 (SIDRA, tabela 10281 - resultados preliminares da amostra;
tabela 4709 - população residente). Reproduz a tabela do Apêndice C da monografia (overleaf/PosTexto/apendicec.tex), para o Brasil e o
Paraná, que avalia se a renda de referência nacional do Mini-Censo Confea vale fora dos grandes centros.

Uso: python docs/renda_por_porte_censo2022.py
"""
import json
import urllib.request

SM_2022 = 1212.0
UF_PARANA = "41"

RENDIMENTO = ("https://apisidra.ibge.gov.br/values/t/10281/n6/all/v/13535,13536,13537/p/2022"
              "/c2/6794/c86/95251/c1568/99713/c526/15349")
POPULACAO = "https://apisidra.ibge.gov.br/values/t/4709/n6/all/v/93/p/2022"

CAPITAIS = {
    "1100205", "1302603", "1200401", "5002704", "1600303", "5300108", "1400100", "5103403", "1721000",
    "3550308", "2211001", "3304557", "1501402", "5208707", "2927408", "4205407", "2111300", "2704302",
    "4314902", "4106902", "3106200", "2304400", "2611606", "2507507", "2800308", "2408102", "3205309",
}

CLASSES = [
    (0, 20_000, "< 20 mil"),
    (20_000, 50_000, "20 a < 50 mil"),
    (50_000, 100_000, "50 a < 100 mil"),
    (100_000, 500_000, "100 a < 500 mil"),
    (500_000, float("inf"), "500 mil ou mais"),
]


def baixar(url):
    with urllib.request.urlopen(url, timeout=300) as resposta:
        return json.loads(resposta.read().decode("utf-8"))[1:]


def numero(valor):
    try:
        return float(valor)
    except ValueError:
        return None


def media_ponderada(municipios):
    validos = [m for m in municipios if m.get("13535") and m.get("13536")]
    pessoas = sum(m["13535"] for m in validos)
    massa = sum(m["13535"] * m["13536"] for m in validos)
    return pessoas, massa / pessoas


def main():
    municipios = {}
    for linha in baixar(RENDIMENTO):
        m = municipios.setdefault(linha["D1C"], {"nome": linha["D1N"]})
        m[linha["D2C"]] = numero(linha["V"])
    for linha in baixar(POPULACAO):
        if linha["D1C"] in municipios:
            municipios[linha["D1C"]]["pop"] = numero(linha["V"])

    def linha(rotulo, grupo):
        grupo = list(grupo)
        if not grupo:
            print(f"{rotulo:<18} sem municípios")
            return
        pessoas, media = media_ponderada(grupo)
        print(f"{rotulo:<18} municípios={len(grupo):>5}  ocupados={pessoas:>10,.0f}  "
              f"média=R$ {media:>8,.0f}  ({media / SM_2022:.1f} SM)")

    def recorte(titulo, selecionados):
        print(f"\n== {titulo} ({len(selecionados)} municípios)")
        linha("Total", selecionados.values())
        for minimo, maximo, rotulo in CLASSES:
            linha(rotulo, [m for m in selecionados.values() if minimo <= m["pop"] < maximo])
        linha("Capitais", [m for c, m in selecionados.items() if c in CAPITAIS])
        linha("Demais municípios", [m for c, m in selecionados.items() if c not in CAPITAIS])

    com_pop = {c: m for c, m in municipios.items() if m.get("pop")}
    recorte("Brasil", com_pop)
    recorte("Paraná", {c: m for c, m in com_pop.items() if c.startswith(UF_PARANA)})

    pb = municipios["4118501"]
    print(f"Pato Branco (PR): pop={pb['pop']:,.0f}  ocupados={pb['13535']:,.0f}  "
          f"média=R$ {pb['13536']:,.0f} ({pb['13536'] / SM_2022:.1f} SM)  "
          f"mediana=R$ {pb['13537']:,.0f} ({pb['13537'] / SM_2022:.1f} SM)")


if __name__ == "__main__":
    main()
