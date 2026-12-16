<p align="center">
  <img src="assets/demo.gif" width="820" alt="Torre de Babel em miniatura: balões em velmira, tarku, solenne e português surgem ao redor do zigurate enquanto as traduções da demo aparecem com suas confianças">
</p>

<p align="center">
  <img src="assets/logo.svg" width="96" alt="Torre de Babel em miniatura com balões de fala em várias línguas">
</p>

<h1 align="center">ARA 990 — Tradução Universal</h1>

<p align="center"><em>Qualquer língua para qualquer língua, com a nuance à mostra.</em></p>

<p align="center">
  <img src="assets/print.png" width="820" alt="Torre de Babel com balões de saudação e a tábua com as traduções da demo e suas confianças">
</p>

O **Tradução Universal** é um tradutor de brinquedo entre português e
três línguas **fictícias** — **velmira**, **tarku** e **solenne** — com
um dicionário de **50 conceitos**. A tradução passa pelo conceito
(pivô), palavra a palavra, e em vez de fingir fluência ele mostra o
trabalho: **ambiguidade sinalizada** (*manga* é fruta ou roupa?),
**contexto para desambiguar**, **nuance** de cada palavrinha
(*tuk* em tarku é seco: carinho entre amigos, brusco com estranhos),
palavras **desconhecidas marcadas** `⟦assim?⟧` e uma **confiança**
honesta por palavra e da frase. Tudo **100% na sua máquina**, em
Python só com a biblioteca padrão.

> **Honestidade:** é um **modelo de brinquedo rotulado**. As línguas
> velmira, tarku e solenne não existem; o dicionário tem 50 conceitos
> e nenhuma gramática de verdade. Não traduz línguas reais, não usa
> rede nem modelo de linguagem. O valor dele é enxergar, em miniatura,
> os problemas reais da tradução: ambiguidade, nuance e confiança.

É o agente **990** da família ARA (9xx — Inteligência & Pesquisa).

## A demonstração

`./bin/ara990 demo` traduz seis frases fixas (data de referência
2026-12-16), sempre com os mesmos valores:

| # | Frase | Tradução | Confiança |
|---|---|---|---|
| 1 | Olá amigo, eu vejo a lua e a estrela (pt→velmira) | Selu amika, mi vida la luna i la stela | 0,98 |
| 2 | Eu quero a manga (pt→tarku) | Men qalaim ol mango | 0,87 |
| 3 | Eu quero a manga, contexto *fruta* | Men qalaim ol mango | 0,95 |
| 4 | Selu amika, mi ama musika (velmira→pt) | Olá amigo, eu amo música | 0,98 |
| 5 | O banco perto da ponte, contexto *dinheiro* (pt→solenne) | Le banque proche de-la ponte | 0,95 |
| 6 | Eu vejo o computador (pt→velmira) | Mi vida la ⟦computador?⟧ | 0,76 |

Repare nas frases 2 e 3: a mesma frase, mas com o contexto *fruta* a
ambiguidade de *manga* se resolve e a confiança sobe de 0,87 para
0,95. Na 6, *computador* não está no dicionário — e o brinquedo
admite, marcando a palavra em vez de inventar uma tradução.

<p align="center">
  <img src="assets/grafico.svg" width="820" alt="Confiança geral de cada frase da demo, gerada pelo próprio código">
</p>

## Como o brinquedo traduz

1. Cada conceito do dicionário tem uma forma em cada língua
   (ex.: *lua* = `luna` / `ai` / `lune`).
2. A frase é quebrada em palavras; cada uma é procurada na língua de
   origem (sem acento e sem caixa) e sai na forma da língua de destino.
3. Forma com mais de um conceito (*manga*, *banco*, *vela* em pt;
   *kora* = rio/mar em tarku) é **ambígua**: sem contexto, escolhe a
   primeira, lista as alternativas e derruba a confiança; com
   `--contexto fruta|roupa|dinheiro|sentar|barco|luz`, resolve.
4. Confiança por palavra: 0,98 conhecida · 0,85 ambígua resolvida pelo
   contexto · 0,55 ambígua sem contexto · 0,10 desconhecida. A geral é
   a média — um número do brinquedo, não uma medida de qualidade real.

## Como rodar

Requer Python 3.10+ (só biblioteca padrão, zero dependências).

```sh
./bin/ara990 demo                                   # frases fixas da demo
./bin/ara990 traduzir exemplo/frase.json            # traduz um JSON {texto,de,para,contexto}
./bin/ara990 traduzir --texto "olá amigo" --para tarku
./bin/ara990 traduzir --texto "eu quero a manga" --para tarku --contexto roupa
./bin/ara990 grafico assets/grafico.svg             # gráfico SVG da demo
./bin/ara990 serve                                  # torre web em http://127.0.0.1:9900
./bin/ara990 --version
```

Línguas: `pt`, `velmira`, `tarku`, `solenne` — qualquer direção,
inclusive entre as fictícias (o pivô é o conceito).

## API local

Com `serve` no ar (só `127.0.0.1:9900`, sem rede externa):

| Rota | O que devolve |
|---|---|
| `GET /` | a torre de Babel em miniatura com balões e a tábua de tradução |
| `GET /api/health` | `{"ok": true, "agente": "ara990", "nome": "Tradução Universal", "porta": 9900, "brinquedo": true}` |
| `GET /api/demo` | as seis frases da demo com tokens, nuances e confianças |
| `POST /api/traduzir` | corpo `{"texto": "...", "de": "pt", "para": "tarku", "contexto": "fruta"}` → tradução completa |

## Testes

```sh
make test    # 16 testes: núcleo, ambiguidade/contexto, demo e gráfico
             # determinísticos, servidor (health/demo/POST/página/404)
make check   # testes + gráfico byte a byte + demo + exemplo
```

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1`, não há rede
externa, CDN, contas nem telemetria. Nada do que você digitar sai da
sua máquina.

## Licença

MIT — veja [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.
