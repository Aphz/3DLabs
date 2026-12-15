# 004 · Cura · perfiles ordenados y ventilador de capa

**Objetivo:** pocos perfiles, con nombre claro, y anotado qué cambia entre uno y otro. Ajustar el ventilador de capa según material, altura y solidez de la pieza.

## Estado
- Cura 5.14.1 (Intel), instalado 2026-12-15. Máquina activa: «Creality Ender-3 / Ender-3 v2».
- Existe también la máquina «CHEP Ender-3 v2» (duplicado; decidir si se elimina).
- Perfil existente «PETG MEC Calibrado»: 250 °C, cama 75 °C, 60 mm/s, retracción 0,8 mm, ventilador máx 50 %, Z-hop apagado.
- Pendiente: volumen de impresión en Cura (235×235) vs firmware (230×230).

## Convención de perfiles
`<material> · <uso> · vN` (ej. `PETG · mecánico · v1`). Cada perfil exportado va a `cura/perfiles/` con su tabla de diferencias aquí.

## Bitácora
- **2026-12-15** — Hilo abierto.
- **2026-12-15** — Prueba 1 (`mount.stl`, 59×32×46 mm, sin soportes) sobre «PETG MEC Calibrado» + ajustes de usuario:
  | Ajuste | Perfil base | Prueba 1 | Por qué |
  |---|---|---|---|
  | Soportes | sí (árbol) | **no** | lo pide la pieza |
  | Adherencia | skirt | **brim 4 mm, separación 0,1 mm** | brim que se despega fácil |
  | Z-hop | apagado | **0,4 mm (solo si choca)** | evitar choques con bordes levantados |
  | Tiempo mín. de capa | 4,2 s | **8 s** | pieza chica: que cada capa enfríe |
  | Relleno | 30 % gyroid | 18 % (ya estaba) | — |
- **2026-12-15 17:55** — Prueba 1 lanzada: G-code subido por USB a la SD de la impresora (`MOUNT1.GCO`, 2,8 MB, ~12 KB/s, 0 errores) e iniciada desde la SD. Estimado Cura: 94 min, 3,85 m de filamento.
