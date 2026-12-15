# 001 · Ender · nivelación y malla UBL

**Objetivo:** que la malla se use en cada impresión y cubra la mayor área posible.

## Bitácora
- **2026-12-15** — Malla 9×9 existente: válida y plana (−0,12 a +0,09 mm; franja más baja hacia X≈175), pero **apagada** (`M420 S0`); el start G-code de Cura no la activaba → nunca se usó al imprimir.
- **2026-12-15** — Cura: agregado `M420 S1` tras `G28` en la máquina «Creality Ender-3 / Ender-3 v2» (G28 apaga la malla). Migrado a Cura 5.14.1.
- **2026-12-15** — Borde de malla izquierdo/delantero de 25 a 10 mm (`C29 L10 F10`). Derecha/atrás ya al máximo alcanzable por la sonda (X≈198, Y≈189); fuera de eso UBL extrapola.
- **2026-12-15** — Nueva medición: cama 60 °C, `G28`, `G29 P1`, `G29 P3`, `G29 S0`, `M500`.
- **2026-12-15** — Decisión de Nicolás: compensación de malla durante toda la impresión (sin fade): `M420 Z0` + `M500`.

## Próximo paso
- Prueba de impresión PETG con la malla activa.
