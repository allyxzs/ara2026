.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2026 demo
grafico:
	./bin/ara2026 grafico assets/grafico.svg
serve:
	./bin/ara2026 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2026 grafico /tmp/ara2026-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2026-grafico-check.svg
	./bin/ara2026 demo > /dev/null
	./bin/ara2026 board exemplo/yard.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
