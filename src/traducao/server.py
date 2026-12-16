"""Servidor local do ARA 990 (só 127.0.0.1, só stdlib)."""

from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import demo, traduzir
from .web import PAGINA_HTML

PORTA_PADRAO = 9900


class Manipulador(BaseHTTPRequestHandler):
    def _enviar(self, status: int, corpo: bytes, tipo: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", tipo)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def _json(self, status: int, valor) -> None:
        self._enviar(status, json.dumps(valor, ensure_ascii=False).encode("utf-8"),
                     "application/json; charset=utf-8")

    def do_GET(self):  # noqa: N802 (nome da stdlib)
        rota = self.path.split("?")[0]
        if rota == "/":
            self._enviar(200, PAGINA_HTML.encode("utf-8"),
                         "text/html; charset=utf-8")
        elif rota == "/api/health":
            self._json(200, {"ok": True, "agente": "ara990",
                             "nome": "Tradução Universal",
                             "porta": PORTA_PADRAO, "brinquedo": True})
        elif rota == "/api/demo":
            self._json(200, demo())
        else:
            self._json(404, {"erro": "rota desconhecida"})

    def do_POST(self):  # noqa: N802
        rota = self.path.split("?")[0]
        if rota != "/api/traduzir":
            self._json(404, {"erro": "rota desconhecida"})
            return
        try:
            tamanho = int(self.headers.get("Content-Length") or 0)
            if tamanho > 64 * 1024:
                raise ValueError("corpo grande demais (máx. 64 KB)")
            bruto = self.rfile.read(tamanho) if tamanho else b"{}"
            pedido = json.loads(bruto.decode("utf-8") or "{}")
            if not isinstance(pedido, dict):
                raise ValueError("corpo precisa ser um objeto JSON")
            self._json(200, traduzir(
                pedido.get("texto", ""), pedido.get("de", "pt"),
                pedido.get("para", "velmira"), pedido.get("contexto")))
        except (ValueError, json.JSONDecodeError) as e:
            self._json(400, {"erro": str(e)})

    def log_message(self, formato, *args):  # silêncio
        pass


def criar_servidor(porta: int = PORTA_PADRAO) -> ThreadingHTTPServer:
    return ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)


def servir(porta: int = PORTA_PADRAO) -> None:
    servidor = criar_servidor(porta)
    print(f"ARA 990 — torre de Babel em http://127.0.0.1:{porta} (só nesta máquina)")
    print("Tradutor de brinquedo rotulado: línguas fictícias, sem rede.")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
