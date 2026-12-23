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
- **2026-12-19** — Revisión antes de imprimir `base_angulada_ducha.gcode` (solo lectura): el start G-code de la máquina «Creality Ender-3 / Ender-3 v2» en Cura sigue con `G28` → `M420 S1`; ese archivo no se modifica desde el 2026-12-15, porque los cambios del 19-dic tocaron perfil, ajustes de usuario y post-procesado, no el start G-code. El G-code se cortó con esa máquina, así que trae `M420 S1` y la malla se carga. No se pudo abrir el archivo de la SD porque ya estaba en la impresora y no quedó copia en el Mac. Tras el flasheo del 16-dic la malla 9×9 quedó restaurada en EEPROM con fade OFF (hilo 003).
- **2026-12-20** — Verificado en el archivo: `base_angulada_ducha.gcode` trae `M420 S1`. Los G-code antiguos de la SD no lo traían y se retiraron (hilo 004).
- **2026-12-22** — Malla nueva para TPU, **cama a 55 °C** (3 min de reposo): `C29 T55`, `G28`, `G29 P1`, `G29 S0`, `C29 T60`, `M500`. 81 puntos, rango −0,087 a +0,095 mm (**0,182 mm**; antes 0,215). [Reporte](../impresoras/ender-3-v2/malla-2026-12-22.txt). La columna X≈175 sigue baja y la de X≈197 bajó hasta 0,066 mm respecto del 15-dic.
  - Un punto dio «Probing Failed» (hacia el 58 de 81). El firmware siguió solo y la malla quedó completa. Si se repite, revisar la sonda. Un script no debe cortar la escucha por ese mensaje.
- **2026-12-23** — Malla nueva para PETG (pedido de Nicolás), **cama a 75 °C** (3 min de reposo) y hotend apagado. 81 puntos, rango −0,097 a +0,113 mm (**0,210 mm**). [Reporte](../impresoras/ender-3-v2/malla-2026-12-23.txt). La anterior queda en [malla-2026-12-22.txt](../impresoras/ender-3-v2/malla-2026-12-22.txt).
  - Comparada con la de 55 °C: ningún punto cambia más de 0,053 mm. El borde derecho (X≈197) bajó entre 0,011 y 0,053 mm en todas las filas; la columna X≈175, entre 0,010 y 0,044.
  - Atrás a la derecha (X 150–197, Y 144–188) sigue el escalón: de X≈150 a X≈175 la cama baja 0,10–0,12 mm. El cambio de temperatura ahí es de 0,04 mm o menos, así que **no explica por sí solo** la separación del brim que vio Nicolás en el último modelo (primera capa, atrás a la derecha).
  - Otra vez un «Probing Failed» en el punto 58 de 81, el mismo número que el 22-dic. La malla quedó completa. Al repetirse, falta revisar la sonda.
