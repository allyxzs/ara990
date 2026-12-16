"""Testes do ARA 990: núcleo, demo/grafico determinísticos e servidor."""

import json
import sys
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from traducao.core import cobertura, demo, grafico_svg, traduzir  # noqa: E402
from traducao.server import criar_servidor  # noqa: E402


class TestNucleo(unittest.TestCase):
    def test_frase_conhecida(self):
        r = traduzir("Olá amigo, eu vejo a lua e a estrela", "pt", "velmira")
        self.assertEqual(r["traducao"], "Selu amika, mi vida la luna i la stela")
        self.assertAlmostEqual(r["confianca_geral"], 0.98)
        self.assertEqual(r["ambiguas"], [])
        self.assertEqual(r["desconhecidas"], [])

    def test_ambigua_sem_contexto_avisa_e_derruba_confianca(self):
        r = traduzir("Eu quero a manga", "pt", "tarku")
        self.assertIn("manga", r["ambiguas"])
        token = [t for t in r["tokens"] if t["original"] == "manga"][0]
        self.assertEqual(token["situacao"], "ambigua")
        self.assertEqual(token["alternativas"], ["jen"])
        self.assertLess(r["confianca_geral"], 0.9)

    def test_contexto_resolve_ambiguidade(self):
        fruta = traduzir("Eu quero a manga", "pt", "tarku", contexto="fruta")
        roupa = traduzir("Eu quero a manga", "pt", "tarku", contexto="roupa")
        self.assertTrue(fruta["traducao"].endswith("mango"))
        self.assertTrue(roupa["traducao"].endswith("jen"))
        self.assertGreater(fruta["confianca_geral"],
                           traduzir("Eu quero a manga", "pt", "tarku")["confianca_geral"])

    def test_desconhecida_marcada(self):
        r = traduzir("Eu vejo o computador", "pt", "velmira")
        self.assertEqual(r["desconhecidas"], ["computador"])
        self.assertIn("⟦computador?⟧", r["traducao"])

    def test_pivo_entre_ficticias_e_volta(self):
        ida = traduzir("Selu amika, mi ama musika", "velmira", "pt")
        self.assertEqual(ida["traducao"], "Olá amigo, eu amo música")
        volta = traduzir("ta dos", "tarku", "solenne")
        self.assertEqual(volta["traducao"], "bonjoura amie")

    def test_ambiguidade_na_lingua_ficticia(self):
        r = traduzir("kora", "tarku", "pt")
        self.assertEqual(r["ambiguas"], ["kora"])
        mar = traduzir("kora", "tarku", "pt", contexto="natureza")
        self.assertIn(mar["traducao"], ("rio", "mar"))

    def test_acentos_e_caixa(self):
        r = traduzir("MUSICA", "pt", "velmira")
        self.assertEqual(r["traducao"], "Musika")
        r2 = traduzir("árvore", "pt", "tarku")
        self.assertEqual(r2["traducao"], "agash")

    def test_nuance_presente(self):
        r = traduzir("obrigado", "pt", "tarku")
        self.assertTrue(any("tuk" in n for n in r["nuances"]))

    def test_erros(self):
        with self.assertRaises(ValueError):
            traduzir("olá", "pt", "klingon")
        with self.assertRaises(ValueError):
            traduzir("   ", "pt", "velmira")
        with self.assertRaises(ValueError):
            traduzir("olá " * 200, "pt", "velmira")

    def test_cobertura(self):
        cob = cobertura()
        self.assertGreaterEqual(cob["conceitos"], 45)
        self.assertIn("manga", cob["linguas"]["pt"]["ambiguas"])
        self.assertIn("kora", cob["linguas"]["tarku"]["ambiguas"])

    def test_demo_deterministica_e_rotulada(self):
        self.assertEqual(demo(), demo())
        d = demo()
        self.assertIn("brinquedo", d["aviso"])
        self.assertEqual(len(d["frases"]), 6)
        # frase 3 (com contexto) confia mais que a 2 (ambígua)
        self.assertGreater(d["frases"][2]["confianca_geral"],
                           d["frases"][1]["confianca_geral"])

    def test_grafico_deterministico(self):
        svg = grafico_svg()
        self.assertEqual(svg, grafico_svg())
        self.assertTrue(svg.startswith("<svg"))
        self.assertIn("confiança da demo", svg)


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(0)
        cls.porta = cls.servidor.server_address[1]
        cls.fio = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.fio.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()
        cls.servidor.server_close()

    def _get(self, rota):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{rota}",
                                    timeout=5) as r:
            return r.status, r.read().decode("utf-8")

    def test_health(self):
        status, corpo = self._get("/api/health")
        self.assertEqual(status, 200)
        dados = json.loads(corpo)
        self.assertEqual(dados, {"ok": True, "agente": "ara990",
                                 "nome": "Tradução Universal", "porta": 9900,
                                 "brinquedo": True})

    def test_demo_e_pagina(self):
        status, corpo = self._get("/api/demo")
        self.assertEqual(status, 200)
        self.assertEqual(len(json.loads(corpo)["frases"]), 6)
        status, pagina = self._get("/")
        self.assertEqual(status, 200)
        self.assertIn("Torre de Babel", pagina)
        self.assertIn("fictícias", pagina)

    def test_post_traduzir(self):
        pedido = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/traduzir",
            data=json.dumps({"texto": "olá amigo", "de": "pt",
                             "para": "tarku"}).encode("utf-8"),
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(pedido, timeout=5) as r:
            dados = json.loads(r.read().decode("utf-8"))
        self.assertEqual(dados["traducao"], "ta dos")

    def test_post_invalido_e_rota_404(self):
        pedido = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/traduzir",
            data=b'{"texto": "ola", "para": "klingon"}',
            headers={"Content-Type": "application/json"}, method="POST")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(pedido, timeout=5)
        self.assertEqual(ctx.exception.code, 400)
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self._get("/nada")
        self.assertEqual(ctx.exception.code, 404)


if __name__ == "__main__":
    unittest.main()
