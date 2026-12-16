#!/usr/bin/env python3
"""Gera assets/print.png e assets/demo.gif (820x460) a partir da saída
REAL de `./bin/ara990 demo` — tradução e confiança parseadas na hora.
Cena: torre de Babel em miniatura com balões em várias línguas.
Tradutor de brinquedo rotulado, como no resto do agente."""
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
L, A = 820, 460
FD = "/usr/share/fonts/truetype/dejavu/"


def fonte(nome, tam):
    return ImageFont.truetype(FD + nome, tam)


SERIF_B = lambda t: fonte("DejaVuSerif-Bold.ttf", t)  # noqa: E731
SERIF = lambda t: fonte("DejaVuSerif.ttf", t)  # noqa: E731
SERIF_I = lambda t: fonte("DejaVuSerif.ttf", t)  # noqa: E731
MONO = lambda t: fonte("DejaVuSansMono.ttf", t)  # noqa: E731

BALOES = [("velmira", "Selu, amika!"), ("tarku", "Ta, dos!"),
          ("solenne", "Bonjoura, amie!"), ("português", "Olá, amigo!")]


def ler_demo():
    saida = subprocess.run([str(RAIZ / "bin" / "ara990"), "demo"],
                           capture_output=True, text=True, check=True,
                           cwd=RAIZ).stdout
    traducoes = re.findall(r"^traducao: (.+)$", saida, re.M)
    confiancas = re.findall(r"^confianca_geral: ([\d,]+)$", saida, re.M)
    if len(traducoes) < 6 or len(confiancas) < 6:
        sys.exit("demo inesperada: sem traduções/confianças")
    return traducoes, confiancas


def balao(d, x, y, lingua, texto):
    w = max(d.textlength(texto, font=SERIF(16)),
            d.textlength(lingua.upper(), font=MONO(10))) + 28
    d.rounded_rectangle([x, y, x + w, y + 46], radius=18,
                        fill=(255, 250, 240), outline=(138, 106, 66), width=2)
    d.polygon([(x + w / 2 - 6, y + 44), (x + w / 2 + 8, y + 44),
               (x + w / 2 + 2, y + 58)], fill=(255, 250, 240),
              outline=(138, 106, 66))
    d.text((x + 14, y + 6), lingua.upper(), font=MONO(10), fill=(138, 106, 66))
    d.text((x + 14, y + 20), texto, font=SERIF(16), fill=(91, 58, 30))


def torre(d, cx=250, base=418):
    andares = [(300, 66, (217, 160, 91)), (240, 62, (224, 170, 99)),
               (182, 58, (217, 160, 91)), (126, 54, (224, 170, 99)),
               (76, 46, (217, 160, 91))]
    y = base
    topos = []
    for largura, altura, cor in andares:
        d.rectangle([cx - largura / 2, y - altura, cx + largura / 2, y],
                    fill=cor, outline=(138, 90, 43), width=2)
        for fx in range(int(cx - largura / 2) + 34, int(cx + largura / 2) - 10, 42):
            d.line([fx, y - altura, fx, y], fill=(185, 127, 62), width=1)
        d.line([cx - largura / 2, y - altura / 2, cx + largura / 2, y - altura / 2],
               fill=(185, 127, 62), width=1)
        d.rounded_rectangle([cx - 9, y - altura + 14, cx + 9, y - 8], radius=9,
                            fill=(91, 58, 30))
        topos.append((cx - largura / 2, cx + largura / 2, y - altura, y))
        y -= altura
    d.polygon([(cx - 16, y), (cx, y - 42), (cx + 16, y)], fill=(176, 58, 46),
              outline=(138, 90, 43))
    d.ellipse([cx - 5, y - 52, cx + 5, y - 42], fill=(201, 138, 45))
    # rampa espiral
    pontos = []
    for i, (x0, x1, yt, yb) in enumerate(topos):
        pontos += [(x0, yb), (x1, yt)] if i % 2 == 0 else [(x1, yb), (x0, yt)]
    d.line(pontos, fill=(91, 58, 30, 140), width=5)


def cena(traducoes, confiancas, n_baloes=4, revelar=1.0):
    img = Image.new("RGB", (L, A), (243, 231, 207))
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([70, 402, 430, 434], fill=(226, 210, 174))
    torre(d)
    posicoes = [(18, 96), (330, 120), (30, 196), (342, 232)]
    for (lingua, texto), (x, y) in zip(BALOES[:n_baloes], posicoes):
        balao(d, x, y, lingua, texto)
    d.text((462, 26), "ARA 990 · Torre de Babel", font=SERIF_B(22),
           fill=(91, 58, 30))
    d.text((470, 60), "Tradução Universal — brinquedo rotulado,",
           font=SERIF_I(14), fill=(138, 106, 66))
    d.text((470, 80), "línguas fictícias, confiança à mostra",
           font=SERIF_I(14), fill=(138, 106, 66))
    # tábua com frases da demo
    d.rounded_rectangle([462, 112, 792, 424], radius=8, fill=(232, 213, 168),
                        outline=(138, 106, 66), width=3)
    d.text((482, 126), "DA DEMO (confiança geral)", font=MONO(12),
           fill=(138, 106, 66))
    y = 152
    for i, (traducao, conf) in enumerate(zip(traducoes, confiancas), 1):
        if i / 6 > revelar:
            break
        valor = float(conf.replace(",", "."))
        cor = (46, 111, 94) if valor >= 0.9 else (
            (201, 138, 45) if valor >= 0.7 else (176, 58, 46))
        texto = traducao.replace("⟦", "[").replace("⟧", "]")
        texto = texto if len(texto) <= 30 else texto[:29] + "…"
        d.text((482, y), f"{i}. {texto}", font=SERIF(15), fill=(91, 58, 30))
        d.rectangle([482, y + 22, 700, y + 32], fill=(226, 210, 174))
        d.rectangle([482, y + 22, 482 + 218 * valor, y + 32], fill=cor)
        d.text((708, y + 18), conf, font=MONO(13), fill=(91, 58, 30))
        y += 44
    return img


def main():
    traducoes, confiancas = ler_demo()
    cena(traducoes, confiancas).save(RAIZ / "assets" / "print.png")
    quadros = []
    for n in (1, 2, 3, 4):
        quadros.append(cena(traducoes, confiancas, n_baloes=n, revelar=0))
    for passo in range(1, 7):
        quadros.append(cena(traducoes, confiancas, revelar=passo / 6))
    quadros += [quadros[-1]] * 4
    quadros[0].save(RAIZ / "assets" / "demo.gif", save_all=True,
                    append_images=quadros[1:], duration=420, loop=0)
    print("assets/print.png e assets/demo.gif gerados")


if __name__ == "__main__":
    main()
