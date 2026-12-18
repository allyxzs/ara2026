<p align="center"><img src="assets/demo.gif" alt="ARA 2026 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2026 logo" width="120"></p>

# ARA 2026 — Quadro de Automação Portuária

**Faixas de guindastes automatizados e oferta de AGVs em um quadro — vazão e tempo para zerar a fila, localmente.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2026/actions/workflows/ci.yml/badge.svg)

## O que faz

ARA 2026 organiza faixas automatizadas do pátio de contêineres: a partir do tempo de ciclo do guindaste, contêineres na fila, número de AGVs e nível de bateria, calcula a vazão da faixa (limitada pelo guindaste ou pelos AGVs), os minutos para zerar a fila e um índice de saúde da faixa.

- Dashboard escuro premium com metáfora visual própria, números grandes e filtro/ordenação por índice
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, gráfico SVG do próprio código

## Interface

![ARA 2026](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara2026 demo
./bin/ara2026 board exemplo/yard.json
./bin/ara2026 grafico assets/grafico.svg
./bin/ara2026 serve   # http://127.0.0.1:20260
make check
```

## Demo determinística

```text
ARA 2026 — Port Automation Board (demo, 2026-12-18)
- Lane A1            score   73.9  watch    moves/h    37.9  clear queue (min)    66.5  crane-limited lane
- Lane A2            score   53.8  alert    moves/h    32.7  clear queue (min)   122.8  crane-limited lane
- Lane B1            score   87.5  good     moves/h    45.0  clear queue (min)    33.3  crane-limited lane
- Lane B2            score   35.4  critical moves/h    27.7  clear queue (min)   195.0  charge AGVs: battery critical
- Lane C1            score   65.5  watch    moves/h    36.0  clear queue (min)    85.0  crane-limited lane
5 items · avg score 63.2 · 2 alerts · worst Lane B2
```

## Entrada de exemplo

[`exemplo/yard.json`](exemplo/yard.json) — Dados fictícios e fixos (data de referência 2026-12-18), totalmente offline. Formato de entrada: `{"items": [{{"name": "...", ...}}]}` — veja o arquivo para os campos exatos.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | verificação de saúde: `{"ok":true,"agente":"ara2026","porta":20260}` |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/board` | avalia seus próprios itens `{"items":[...]}` |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Isto é um quadro local com números que você fornece. Não substitui o sistema operacional do terminal, as regras da autoridade portuária nem os intertravamentos de segurança de guindastes/AGVs. Mantenha pessoas fora das faixas automatizadas conforme os procedimentos oficiais do terminal.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
