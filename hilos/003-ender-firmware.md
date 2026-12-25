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
- **2026-12-16 17:30** — **Flasheado OK**: pantalla «2.1.4 MRiscoC 20261215 CUSTOM BUILD»; M115 confirma `Ender3V2-422-BLTUBL-T13-MPC` (Dec 15 2026). EEPROM volvió a valores de fábrica (E 93, offsets −41,5/−7, malla 5×5) como se esperaba → restaurado con `restaurar-config.gcode` + `M500`. Verificado: E 431,4 · offset −31,4/−40,4/−3,32 · área 230×230×248 · MPC igual · **junction deviation J0,10** · malla 9×9 igual al respaldo (±0,001 mm) · fade OFF. MPC autotune no repetido (mismo hardware y valores).
- **2026-12-25** — Pantalla identificada con foto de Nicolás: **DACAI** 3102020079, V415, Rev 1.3 (la foto de referencia de MRiscoC es la misma pieza, Rev 1.4). Explica que la miniatura no se vea: esta pantalla necesita firmware propio. Paquete: `display assets/dacai_update.zip` de MRiscoC (`private/` + `firmware.zlib`), igual al publicado hoy, íntegro, con `9.zico`, el juego que pide el firmware instalado. La placa principal ya tiene la última versión publicada (20260106). **Instalado el mismo día** (ver abajo). Riesgo: no hay copia del firmware actual de la pantalla; hay reportes de pantalla negra en Ender-3 S1 con firmware de pantalla más nuevo ([966](https://github.com/mriscoc/Ender3V2S1/issues/966)).
- **2026-12-25** — **Firmware de la pantalla DACAI instalado** (Nicolás). Pantalla azul con barra de progreso, mensaje de actualización exitosa y paso al splash de Creality, que quedó pegado con los porcentajes y la temperatura dibujados encima. Se resolvió apagando, sacando la SD de la pantalla y encendiendo: menú e íconos normales, malla 0 cargada. No llegó a verse el naranja que indica la guía. **Vista previa comprobada** con `PLA_catapulta_y_shingeki.gcode` (foto de Nicolás).
