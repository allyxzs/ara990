"""CLI do ARA 990: demo, traduzir, grafico, serve."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .core import AVISO, LINGUAS, demo, grafico_svg, traduzir
from .server import PORTA_PADRAO, servir


def imprimir_traducao(r: dict) -> None:
    ctx = f" contexto={r['contexto']}" if r["contexto"] else ""
    print(f"{r['de']}→{r['para']}{ctx}: {r['original']}")
    print(f"traducao: {r['traducao']}")
    print(f"confianca_geral: {r['confianca_geral']:.2f}".replace(".", ","))
    for t in r["tokens"]:
        extra = ""
        if t.get("alternativas"):
            extra = f" (alternativas: {', '.join(t['alternativas'])})"
        print(f"  {t['original']} -> {t['traducao']} "
              f"[{t['situacao']} {t['confianca']:.2f}]{extra}".replace(".", ","))
    for n in r["nuances"]:
        print(f"  nuance: {n}")


def imprimir_demo() -> None:
    d = demo()
    print("ARA 990 — Tradução Universal (torre de Babel em miniatura)")
    print(AVISO)
    cob = d["cobertura"]
    print(f"\ndicionario: {cob['conceitos']} conceitos, "
          f"{len(cob['linguas'])} línguas")
    for codigo, info in cob["linguas"].items():
        amb = ", ".join(info["ambiguas"]) or "nenhuma"
        print(f"  {codigo} ({info['nome']}): {info['formas']} formas, "
              f"ambíguas: {amb}")
    for i, frase in enumerate(d["frases"], 1):
        print(f"\n[{i}]")
        imprimir_traducao(frase)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="ara990",
        description=("ARA 990 — Tradução Universal (torre de Babel em "
                     "miniatura). Tradutor de brinquedo rotulado entre "
                     "português e três línguas fictícias, com ambiguidade, "
                     "nuance e confiança à mostra. Sem rede."),
    )
    parser.add_argument("--version", action="version",
                        version=f"ara990 {__version__}")
    sub = parser.add_subparsers(dest="comando")
    sub.add_parser("demo", help="frases fixas da demonstração")
    p_trad = sub.add_parser("traduzir", help="traduz um arquivo JSON ou flags")
    p_trad.add_argument("arquivo", nargs="?",
                        help="JSON {texto,de,para,contexto} (veja exemplo/frase.json)")
    p_trad.add_argument("--texto")
    p_trad.add_argument("--de", default=None, choices=list(LINGUAS))
    p_trad.add_argument("--para", default=None, choices=list(LINGUAS))
    p_trad.add_argument("--contexto", default=None)
    p_graf = sub.add_parser("grafico", help="confiança das frases da demo em SVG")
    p_graf.add_argument("arquivo", nargs="?", help="saída (padrão: stdout)")
    p_serve = sub.add_parser("serve", help=f"torre web em 127.0.0.1:{PORTA_PADRAO}")
    p_serve.add_argument("--porta", type=int, default=PORTA_PADRAO)
    args = parser.parse_args(argv)
    try:
        if args.comando is None:
            parser.print_help()
        elif args.comando == "demo":
            imprimir_demo()
        elif args.comando == "traduzir":
            pedido: dict = {}
            if args.arquivo:
                with open(args.arquivo, encoding="utf-8") as f:
                    pedido = json.load(f)
                if not isinstance(pedido, dict):
                    raise ValueError("arquivo precisa conter um objeto JSON")
            for campo in ("texto", "de", "para", "contexto"):
                valor = getattr(args, campo)
                if valor is not None:
                    pedido[campo] = valor
            print(AVISO)
            imprimir_traducao(traduzir(
                pedido.get("texto", ""), pedido.get("de", "pt"),
                pedido.get("para", "velmira"), pedido.get("contexto")))
        elif args.comando == "grafico":
            svg = grafico_svg()
            if args.arquivo:
                with open(args.arquivo, "w", encoding="utf-8") as f:
                    f.write(svg)
            else:
                sys.stdout.write(svg)
        elif args.comando == "serve":
            servir(args.porta)
    except (ValueError, OSError, json.JSONDecodeError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
