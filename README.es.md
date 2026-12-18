<p align="center"><img src="assets/demo.gif" alt="ARA 2026 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2026 logo" width="120"></p>

# ARA 2026 — Tablero de Automatización Portuaria

**Carriles de grúas automatizadas y oferta de AGV en un tablero — rendimiento y tiempo para vaciar la cola, localmente.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2026/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 2026 organiza carriles automatizados del patio de contenedores: a partir del tiempo de ciclo de la grúa, contenedores en cola, número de AGV y nivel de batería, calcula el rendimiento del carril (limitado por la grúa o por los AGV), los minutos para vaciar la cola y un índice de salud del carril.

- Panel oscuro premium con metáfora visual propia, números grandes y filtro/orden por índice
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código

## Interfaz

![ARA 2026](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara2026 demo
./bin/ara2026 board exemplo/yard.json
./bin/ara2026 grafico assets/grafico.svg
./bin/ara2026 serve   # http://127.0.0.1:20260
make check
```

## Demo determinista

```text
ARA 2026 — Port Automation Board (demo, 2026-12-18)
- Lane A1            score   73.9  watch    moves/h    37.9  clear queue (min)    66.5  crane-limited lane
- Lane A2            score   53.8  alert    moves/h    32.7  clear queue (min)   122.8  crane-limited lane
- Lane B1            score   87.5  good     moves/h    45.0  clear queue (min)    33.3  crane-limited lane
- Lane B2            score   35.4  critical moves/h    27.7  clear queue (min)   195.0  charge AGVs: battery critical
- Lane C1            score   65.5  watch    moves/h    36.0  clear queue (min)    85.0  crane-limited lane
5 items · avg score 63.2 · 2 alerts · worst Lane B2
```

## Entrada de ejemplo

[`exemplo/yard.json`](exemplo/yard.json) — Datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión. Formato de entrada: `{"items": [{{"name": "...", ...}}]}` — vea el archivo para los campos exactos.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | verificación de salud: `{"ok":true,"agente":"ara2026","porta":20260}` |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/board` | evalúa sus propios elementos `{"items":[...]}` |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Se ejecuta solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Sus datos nunca salen de su máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Esto es un tablero local con cifras que usted aporta. No sustituye el sistema operativo de la terminal, las normas de la autoridad portuaria ni los enclavamientos de seguridad de grúas/AGV. Mantenga a las personas fuera de los carriles automatizados según los procedimientos oficiales de la terminal.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
