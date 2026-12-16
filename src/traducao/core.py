"""Núcleo do ARA 990 — Tradução Universal (torre de Babel em miniatura).

Tradutor de BRINQUEDO, rotulado: um pequeno dicionário de conceitos com
formas em português e em três línguas FICTÍCIAS (velmira, tarku e
solenne). A tradução passa pelo conceito (pivô), palavra a palavra,
sinalizando ambiguidade, palavras desconhecidas e nuance — e devolve
uma confiança honesta em vez de fingir fluência. Não traduz línguas
reais além das palavrinhas do dicionário; não usa rede nem modelo.
"""

from __future__ import annotations

import re
import unicodedata

AVISO = (
    "⚠ Tradutor de brinquedo rotulado: dicionário pequeno entre português "
    "e três línguas fictícias (velmira, tarku, solenne). Não é tradução "
    "real, não usa rede nem modelo de linguagem."
)
DATA_REFERENCIA = "2026-12-16"

LINGUAS = {
    "pt": "português",
    "velmira": "velmira (fictícia)",
    "tarku": "tarku (fictícia)",
    "solenne": "solenne (fictícia)",
}

# conceito: (id, pt, velmira, tarku, solenne, contexto, nuance)
# Formas repetidas na mesma língua = ambiguidade de propósito (manga,
# banco, vela em pt; "kora" em tarku), para o brinquedo sinalizar.
CONCEITOS = [
    ("saudacao", "olá", "selu", "ta", "bonjoura", "cumprimento",
     "em velmira, 'selu' serve a qualquer hora; em solenne soa cerimonioso"),
    ("obrigado", "obrigado", "merai", "tuk", "graziea", "cortesia",
     "tarku 'tuk' é seco: entre amigos é carinho, com estranhos soa brusco"),
    ("casa", "casa", "domu", "ger", "maisonne", "moradia",
     "tarku 'ger' é a tenda da família, não o prédio"),
    ("agua", "água", "aqua", "su", "eauve", "natureza", ""),
    ("rio", "rio", "fluma", "kora", "riviere", "natureza",
     "tarku 'kora' cobre rio e mar: o tamanho vem do contexto"),
    ("mar", "mar", "mare", "kora", "mere", "natureza",
     "tarku 'kora' cobre rio e mar: o tamanho vem do contexto"),
    ("sol", "sol", "sola", "nar", "soleil", "natureza", ""),
    ("lua", "lua", "luna", "ai", "lune", "natureza",
     "velmira 'luna' também é nome de criança"),
    ("estrela", "estrela", "stela", "jild", "etoile", "natureza", ""),
    ("vento", "vento", "venta", "jel", "ventte", "natureza", ""),
    ("chuva", "chuva", "pluva", "jam", "pluie", "natureza", ""),
    ("fogo", "fogo", "foca", "ot", "feue", "natureza",
     "solenne 'feue' é o fogo da lareira; incêndio é outra palavra (fora do dicionário)"),
    ("terra", "terra", "tera", "jer", "terre", "natureza",
     "em pt, terra é chão e também o planeta — aqui vale o chão"),
    ("arvore", "árvore", "arba", "agash", "arbre", "natureza", ""),
    ("flor", "flor", "flora", "gul", "fleure", "natureza", ""),
    ("livro", "livro", "libra", "kitep", "livre", "cultura", ""),
    ("historia", "história", "storia", "tarikh", "histoire", "cultura",
     "velmira 'storia' é história contada, não a disciplina"),
    ("musica", "música", "musika", "kui", "musique", "cultura",
     "tarku 'kui' é a melodia tocada, não a partitura"),
    ("ponte", "ponte", "ponta", "kopir", "ponte", "cidade", ""),
    ("cidade", "cidade", "cita", "qala", "ville", "cidade", ""),
    ("caminho", "caminho", "via", "jol", "chemin", "viagem",
     "velmira 'via' é caminho e também 'por meio de'"),
    ("amigo", "amigo", "amika", "dos", "amie", "pessoas",
     "solenne 'amie' não marca gênero; pt obriga a escolher"),
    ("crianca", "criança", "infanta", "bala", "enfante", "pessoas", ""),
    ("tempo", "tempo", "tempa", "waqit", "temps", "abstrato",
     "pt 'tempo' é relógio e clima; aqui vale o relógio"),
    ("noite", "noite", "nota", "tun", "nuite", "tempo", ""),
    ("dia", "dia", "dia", "kun", "jour", "tempo", ""),
    ("grande", "grande", "granda", "ulken", "grande", "qualidade", ""),
    ("pequeno", "pequeno", "pikola", "kishi", "petite", "qualidade", ""),
    ("novo", "novo", "nova", "jana", "nouvelle", "qualidade",
     "velmira 'nova' também é estrela que explode — nuance poética"),
    ("antigo", "antigo", "antika", "eski", "ancienne", "qualidade", ""),
    ("bom", "bom", "bona", "jaqsi", "bonne", "qualidade", ""),
    ("longe", "longe", "longa", "alis", "loinne", "espaço", ""),
    ("perto", "perto", "proksima", "jaqin", "proche", "espaço", ""),
    ("eu", "eu", "mi", "men", "je", "pronome", ""),
    ("voce", "você", "vi", "sen", "vous", "pronome",
     "solenne 'vous' é formal; o informal não está no dicionário"),
    ("nos", "nós", "ni", "biz", "nous", "pronome", ""),
    ("ver", "vejo", "vida", "korem", "vois", "verbo", "forma de 1ª pessoa do presente"),
    ("querer", "quero", "vola", "qalaim", "veux", "verbo", "forma de 1ª pessoa do presente"),
    ("ir", "vou", "ira", "baram", "vais", "verbo", "forma de 1ª pessoa do presente"),
    ("amar", "amo", "ama", "suiem", "aime", "verbo",
     "tarku 'suiem' é amor de família; o romântico é outra palavra"),
    ("artigo-o", "o", "la", "ol", "le", "gramatica",
     "velmira 'la' não marca gênero: o e a viram a mesma palavrinha"),
    ("artigo-a", "a", "la", "ol", "la", "gramatica",
     "velmira 'la' não marca gênero: o e a viram a mesma palavrinha"),
    ("e", "e", "i", "wa", "et", "gramatica", ""),
    ("da", "da", "dela", "dan", "de-la", "gramatica", ""),
    ("manga-fruta", "manga", "manga", "mango", "mangue", "fruta",
     "pt 'manga' é fruta e parte da roupa: ambiguidade clássica"),
    ("manga-roupa", "manga", "manika", "jen", "manche", "roupa",
     "pt 'manga' é fruta e parte da roupa: ambiguidade clássica"),
    ("banco-assento", "banco", "benka", "orin", "banque", "sentar",
     "pt 'banco' é assento e instituição financeira"),
    ("banco-dinheiro", "banco", "banka", "bank", "banque", "dinheiro",
     "pt 'banco' é assento e instituição financeira; solenne 'banque' idem"),
    ("vela-luz", "vela", "kandela", "sham", "bougie", "luz",
     "pt 'vela' ilumina e também move o barco"),
    ("vela-barco", "vela", "vela", "jelken", "voile", "barco",
     "pt 'vela' ilumina e também move o barco"),
]

_IDX = {"pt": 1, "velmira": 2, "tarku": 3, "solenne": 4}


def _normalizar(palavra: str) -> str:
    """Minúsculas sem acento, para casar com o dicionário."""
    sem = unicodedata.normalize("NFKD", palavra.lower())
    return "".join(c for c in sem if not unicodedata.combining(c))


# forma normalizada -> lista de conceitos, por língua
_FORMAS: dict[str, dict[str, list[tuple]]] = {lingua: {} for lingua in LINGUAS}
for _conceito in CONCEITOS:
    for _lingua, _col in _IDX.items():
        _FORMAS[_lingua].setdefault(_normalizar(_conceito[_col]), []).append(_conceito)


def _validar_lingua(codigo) -> str:
    if codigo not in LINGUAS:
        raise ValueError(
            f"língua desconhecida: {codigo!r} (use {', '.join(LINGUAS)})"
        )
    return codigo


def traduzir(texto: str, de: str = "pt", para: str = "velmira",
             contexto: str | None = None) -> dict:
    """Traduz palavra a palavra via conceito-pivô, com confiança honesta.

    Confiança por palavra: 0,98 conhecida única; 0,85 ambígua resolvida
    pelo contexto; 0,55 ambígua sem contexto (escolhe a 1ª e avisa);
    0,10 desconhecida (mantém a palavra marcada). A geral é a média.
    """
    _validar_lingua(de)
    _validar_lingua(para)
    if not isinstance(texto, str) or not texto.strip():
        raise ValueError("texto vazio: digite ao menos uma palavra")
    if len(texto) > 500:
        raise ValueError("texto longo demais para o brinquedo (máx. 500 caracteres)")

    tokens = []
    saida = []
    for bruto in texto.split():
        m = re.match(r"^([^\wÀ-ÿ]*)([\wÀ-ÿ'-]+)([^\wÀ-ÿ]*)$", bruto)
        if not m:
            tokens.append({"original": bruto, "traducao": bruto,
                           "confianca": 1.0, "situacao": "pontuacao"})
            saida.append(bruto)
            continue
        antes, palavra, depois = m.groups()
        candidatos = _FORMAS[de].get(_normalizar(palavra), [])
        if not candidatos:
            traduzida = f"⟦{palavra}?⟧"
            token = {"original": palavra, "traducao": traduzida,
                     "confianca": 0.10, "situacao": "desconhecida",
                     "alternativas": [], "nuance": ""}
        elif len(candidatos) == 1:
            c = candidatos[0]
            traduzida = c[_IDX[para]]
            token = {"original": palavra, "traducao": traduzida,
                     "confianca": 0.98, "situacao": "conhecida",
                     "conceito": c[0], "alternativas": [], "nuance": c[6]}
        else:
            escolhido = None
            if contexto:
                for c in candidatos:
                    if _normalizar(c[5]) == _normalizar(contexto):
                        escolhido = c
                        break
            if escolhido is not None:
                traduzida = escolhido[_IDX[para]]
                token = {"original": palavra, "traducao": traduzida,
                         "confianca": 0.85, "situacao": "ambigua-resolvida",
                         "conceito": escolhido[0],
                         "alternativas": [c[_IDX[para]] for c in candidatos
                                          if c is not escolhido],
                         "nuance": escolhido[6]}
            else:
                c = candidatos[0]
                traduzida = c[_IDX[para]]
                token = {"original": palavra, "traducao": traduzida,
                         "confianca": 0.55, "situacao": "ambigua",
                         "conceito": c[0],
                         "alternativas": [o[_IDX[para]] for o in candidatos[1:]],
                         "nuance": c[6]}
        if palavra[:1].isupper() and traduzida[:1].isalpha():
            traduzida = traduzida[:1].upper() + traduzida[1:]
            token["traducao"] = traduzida
        tokens.append(token)
        saida.append(f"{antes}{traduzida}{depois}")

    confianca = round(sum(t["confianca"] for t in tokens) / len(tokens), 4)
    return {
        "aviso": AVISO,
        "data_referencia": DATA_REFERENCIA,
        "de": de, "para": para,
        "de_nome": LINGUAS[de], "para_nome": LINGUAS[para],
        "contexto": contexto,
        "original": texto,
        "traducao": " ".join(saida),
        "confianca_geral": confianca,
        "tokens": tokens,
        "ambiguas": [t["original"] for t in tokens if t["situacao"] == "ambigua"],
        "desconhecidas": [t["original"] for t in tokens
                          if t["situacao"] == "desconhecida"],
        "nuances": [t["nuance"] for t in tokens if t.get("nuance")],
    }


def cobertura() -> dict:
    """Tamanho do dicionário e formas ambíguas por língua."""
    return {
        "conceitos": len(CONCEITOS),
        "linguas": {
            lingua: {
                "nome": LINGUAS[lingua],
                "formas": len(_FORMAS[lingua]),
                "ambiguas": sorted(f for f, cs in _FORMAS[lingua].items()
                                   if len(cs) > 1),
            }
            for lingua in LINGUAS
        },
    }


FRASES_DEMO = [
    {"texto": "Olá amigo, eu vejo a lua e a estrela", "de": "pt", "para": "velmira"},
    {"texto": "Eu quero a manga", "de": "pt", "para": "tarku"},
    {"texto": "Eu quero a manga", "de": "pt", "para": "tarku", "contexto": "fruta"},
    {"texto": "Selu amika, mi ama musika", "de": "velmira", "para": "pt"},
    {"texto": "O banco perto da ponte", "de": "pt", "para": "solenne",
     "contexto": "dinheiro"},
    {"texto": "Eu vejo o computador", "de": "pt", "para": "velmira"},
]


def demo() -> dict:
    """Demonstração determinística: frases fixas, sem relógio nem sorteio."""
    return {
        "aviso": AVISO,
        "data_referencia": DATA_REFERENCIA,
        "cobertura": cobertura(),
        "frases": [traduzir(**f) for f in FRASES_DEMO],
    }


def grafico_svg() -> str:
    """Confiança geral de cada frase da demo (SVG determinístico)."""
    frases = demo()["frases"]
    largura, altura = 820, 460
    x0, x1 = 300, 760
    linhas = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{largura}" height="{altura}" '
        f'viewBox="0 0 {largura} {altura}">',
        f'<rect width="{largura}" height="{altura}" fill="#f3e7cf"/>',
        '<text x="32" y="42" font-family="Georgia,serif" font-size="24" '
        'fill="#5b3a1e">ARA 990 · Tradução Universal — confiança da demo</text>',
        '<text x="32" y="68" font-family="Georgia,serif" font-size="14" '
        'font-style="italic" fill="#8a6a42">tradutor de brinquedo: ambiguidade e '
        'desconhecidas derrubam a confiança, de propósito</text>',
    ]
    y = 104
    for i, f in enumerate(frases, 1):
        rotulo = f"{i}. {f['de']}→{f['para']}"
        if f["contexto"]:
            rotulo += f" ({f['contexto']})"
        conf = f["confianca_geral"]
        cor = "#2e6f5e" if conf >= 0.9 else ("#c98a2d" if conf >= 0.7 else "#b03a2e")
        linhas.append(
            f'<text x="32" y="{y + 16}" font-family="monospace" font-size="13" '
            f'fill="#5b3a1e">{rotulo}</text>')
        linhas.append(
            f'<text x="150" y="{y + 16}" font-family="monospace" font-size="12" '
            f'fill="#8a6a42">{f["original"][:26]}</text>')
        linhas.append(
            f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="20" fill="#e2d2ae"/>')
        linhas.append(
            f'<rect x="{x0}" y="{y}" width="{(x1 - x0) * conf:.1f}" height="20" '
            f'fill="{cor}"/>')
        linhas.append(
            f'<text x="{x1 + 8}" y="{y + 16}" font-family="monospace" '
            f'font-size="13" fill="#5b3a1e">{conf:.2f}</text>')
        y += 46
    linhas.append(
        '<text x="32" y="424" font-family="Georgia,serif" font-size="13" '
        'fill="#8a6a42">Frase 6 tem palavra fora do dicionário; a 2 é ambígua '
        'sem contexto e a 3, a mesma com contexto.</text>')
    linhas.append("</svg>")
    return "\n".join(linhas) + "\n"
