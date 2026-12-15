# 001 · Ender · nivelación y malla UBL

**Objetivo:** que la malla se use en cada impresión y cubra la mayor área posible.

## Bitácora
- **2026-12-15** — Malla 9×9 existente: válida y plana (−0,12 a +0,09 mm; franja más baja hacia X≈175), pero **apagada** (`M420 S0`); el start G-code de Cura no la activaba → nunca se usó al imprimir.
- **2026-12-15** — Cura: agregado `M420 S1` tras `G28` en la máquina «Creality Ender-3 / Ender-3 v2» (G28 apaga la malla). Migrado a Cura 5.14.1.
- **2026-12-15** — Borde de malla izquierdo/delantero de 25 a 10 mm (`C29 L10 F10`). Derecha/atrás ya al máximo alcanzable por la sonda (X≈198, Y≈189); fuera de eso UBL extrapola.
- **2026-12-15** — Nueva medición (17:05–17:21): cama 60 °C, `G28`, `G29 P1`, `G29 P3`, `G29 S0`, `M500`. Área X10–197 / Y10–188. Rango −0,066 a +0,149 mm (0,215 mm). [Reporte](../impresoras/ender-3-v2/malla-2026-12-15.txt).
  - Mitad delantera (filas 0–3) ~0,1 mm más alta que la trasera.
  - **Columna 7 (X≈175) persiste**: 0,08–0,15 mm más baja que la columna 6 en todas las filas, de adelante hacia atrás → rasgo lineal a lo largo de Y. Hipótesis: defecto o borde de la lámina/cama en esa X, o algo mecánico del eje X en esa posición (boquilla en X≈206). Verificar con regla sobre la cama.
- **2026-12-15** — Decisión de Nicolás: compensación de malla durante toda la impresión (sin fade): `M420 S1 Z0` + `M500` → «Bed Leveling ON, Fade Height OFF».

## Próximo paso
- Prueba de impresión PETG con la malla activa.
