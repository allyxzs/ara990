.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara990 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara990 demo

grafico:
	./bin/ara990 grafico assets/grafico.svg

serve:
	./bin/ara990 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara990 grafico /tmp/ara990-grafico-check.svg
	diff assets/grafico.svg /tmp/ara990-grafico-check.svg
	./bin/ara990 demo > /dev/null
	./bin/ara990 traduzir exemplo/frase.json > /dev/null

clean:
	find . -name __pycache__ -type d -exec rm -rf {} +
