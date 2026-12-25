# Ender-3 V2 — ficha

## Hardware
- Placa Creality 4.2.2 (STM32F103), conexión USB CH340 a **250000 baudios**.
- Sonda CR-Touch, offset X−31,4 Y−40,4 Z−3,32 mm.
- Pantalla **DACAI** (大彩) 3SZCX48270M043, V415, Rev 1.3, Allwinner F1C100s, ranura micro SD propia. Usa la carpeta `private`, no `DWIN_SET`.
- Extrusor/hotend Sprite Pro (directo, hasta 300 °C, termistor tipo 13).
- Carrete al costado, dentro de un deshumidificador.

## Filamentos nuevos (llegaron el 25-12-2026, sellados, 1 kg, 1,75 mm; datos de la etiqueta)
- **PETG negro Tronxy**: 230–260 °C.
- **PETG amarillo transparente** G6192, lote CG6AGAI, sin marca visible: 240–270 °C.
- **PLA+ amarillo eSUN**: 210–230 °C, cama 45–60 °C, ventilador 100 %.

## Firmware instalado
- Pantalla DACAI: firmware de MRiscoC (`dacai_update.zip`) desde el 25-12-2026; muestra la vista previa.
- Desde 2026-12-16: Marlin 2.1.4 MRiscoC 20260106 compilado a medida `Ender3V2-422-BLTUBL-T13-MPC` (junction deviation 0,10). Antes: 2.1.3 del 27-01-2024 con classic jerk. Ver [hilo 003](../../hilos/003-ender-firmware.md).

## Configuración (M503 del 2026-12-15, [copia](m503-2026-12-15.txt))
- Desde 2026-12-24: topes X 232, Y 228, Z 248; malla X 10–200, Y 10–185; Cura 230 × 228. Ver [hilo 004](../../hilos/004-cura-perfiles-ventilador.md).
- Pasos X/Y 80 (eran 81,2 hasta el 2026-12-24) · Z 392,6 · E 431,4.
- Aceleración impresión 500 / viaje 1000 / retracción 800 · jerk X/Y 6,9 · Z máx 10 mm/s.
- Control de temperatura MPC (hotend), PID (cama). Sensor de filamento OFF. Recuperación por corte ON.
- UBL: malla 9×9 en slot 0. Ver [hilo 001](../../hilos/001-ender-nivelacion-malla.md).

## Lo que cuenta Nicolás
- La nivelación física de la cama es buena.
- Falla desde ~10–12 cm de altura: capas corridas, falta de material, despegue o choque, mala unión entre capas, capas más separadas en un extremo.
- Nunca imprimió algo grande; bordes de la cama mal configurados; velocidad sin optimizar; ventilador de capa nunca ajustado.
