# 003 · Ender · firmware MRiscoC 20260106

**Objetivo:** pasar de MRiscoC 20240127 (classic jerk) a 20260106, que trae **junction deviation** por defecto.

## Por qué compilar
La versión gratuita para V2 4.2.2 en GitHub usa termistor 1 (máx. 275 °C); el Sprite Pro necesita termistor 13. Se compila desde el código fuente con los parches oficiales de MRiscoC (`Special_Configurations`): UBL, T13, MPC.

## Cambios sobre `configurations/Ender3V2-422-BLT` (ver `firmware/`)
- UBL en vez de bilineal; `G29_RETRY_AND_RECOVER` off; `OPTIMIZED_MESH_STORAGE` on; `UBL_SAVE_ACTIVE_ON_M500` off.
- `TEMP_SENSOR_0 13`, `HEATER_0_MAXTEMP 300`, `HEATER_0_MINTEMP 5`.
- MPC en vez de PID, con menús de MPC y los valores calibrados de esta máquina (C 9,09 · R 1,0888 · A 0,0598 · F 0,0609).
- Junction deviation (por defecto, `JUNCTION_DEVIATION_MM 0.1`).
- Linear Advance: **no** activado (experimental en MRiscoC; candidato para después).

## Plan
1. Prueba PETG con firmware actual (referencia).
2. Flasheo por SD (lo hace Nicolás) → restaurar configuración por USB desde el M503 → medir malla → MPC autotune.
3. Repetir la misma prueba y comparar.

## Bitácora
- **2026-12-15** — Compilado OK con PlatformIO (`STM32F103RC_creality`, 220 KB): `firmware/Ender3V2-422-BLTUBL-T13-MPC-20260106-JD.bin`, reporta «Marlin 2.1.4 MRiscoC Ender3V2-422-BLTUBL-T13-MPC». SHA-256 `d76e722c95aa985fb14e22239b99e063fa849e3f444462122af1be20d258f551`. **Aún no flasheado.**
- **2026-12-16** — Respaldo completo antes de flashear (`respaldo-pre-flasheo-2026-12-16.txt`: M115, M503, malla). Script de restauración `firmware/restaurar-config.gcode` (29 ajustes + 81 puntos de malla vía `M421`; M205 sin jerk X/Y/Z por junction deviation). Firmware copiado a la SD como `E3V2-MRiscoC-20260106-JD.bin` (SHA-256 verificado).
