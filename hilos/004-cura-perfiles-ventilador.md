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
- **2026-12-15** — Referencia anterior (`base_reflectante_cuna_plana`, impreso antes de activar la malla, brim sin separación): paredes buenas; **brim levantado y despegado en el lado derecho/trasero**, el lado izquierdo adherido. Coincide con la columna baja de la malla (X≈175) sin compensar. Remates de los nervios superiores con gotitas (retracción/costura).
- **2026-12-15** — Prueba 1 al 49 %: Nicolás subió el hotend a **252 °C** (a 250 quedaba blanquecino). Ventilador 50 % (127). Pantalla muestra «60» junto al ícono de velocidad: es la velocidad actual en mm/s (= `speed_print` 60 del perfil), no un porcentaje. Nadie tocó la velocidad.
- Observación: bloque calefactor del Sprite Pro con residuos quemados y **sin calcetín de silicona** → limpiar y poner calcetín (temperatura más estable, menos gotas).
- **2026-12-16** — Resultado prueba 1 (`mount.stl`, soporte GoPro-style para DJI Osmo Nano): terminación buena, sin capas separadas por adherencia. **Falla funcional:** una aleta del broche (la del lado trasero de la cama) se cortó en la raíz con fractura limpia al montarla. Causa: aleta que flexiona en el plano XY hecha con solo 2 paredes (0,8 mm) + 18 % de relleno → la raíz queda casi hueca y concentra la tensión. Además: algo de porosidad en voladizos y una separación de pared en una oreja GoPro al apretarla a mano.
  - Propuesta v1 mecánico: capa 0,20 · **5 paredes** · arriba/abajo 1,6 mm · **relleno 50 % gyroid** · 252 °C · ventilador 40 %.
- **2026-12-16** — Creado perfil **«PETG · mecánico · v1»** (copia de «PETG MEC Calibrado» + cambios; archivos en `cura/perfiles/petg-mecanico-v1/`) y seleccionado en la máquina; ajustes sueltos de usuario limpiados.
  | Ajuste | PETG MEC Calibrado | PETG · mecánico · v1 |
  |---|---|---|
  | Capa | 0,24 | **0,20** (1.ª capa 0,24) |
  | Paredes | 2 | **6** (pedido de Nicolás) |
  | Arriba/abajo | 1,2 mm | **1,6 mm** |
  | Relleno | 30 % gyroid | **50 % gyroid** |
  | Hotend | 250 °C | **252 °C** |
  | Ventilador | máx. 50 % | **fijo 40 %** |
  | Adherencia | skirt | **brim 4 mm, separación 0,1** |
  | Soportes | árbol | **no** |
  | Z-hop | no | **0,4 mm solo si choca** |
  | Tiempo mín. capa | 4,2 s | **8 s** |
- **2026-12-16 ~17:50** — Prueba 2 lanzada con «PETG · mecánico · v1» y firmware 2.1.4 (`MOUNT2.GCO`, 4,0 MB, subido por USB). Estimado: 2 h 16 min, 4,73 m.
- **2026-12-19** — `base_angulada_ducha.stl` (base para soporte de ducha, 56×81,5×52 mm, cara del muro sobre la cama, sin soportes). Perfil «PETG · mecánico · v1» + usuario: **4 paredes, 15 % gyroid** (pieza sin viento ni golpes; con 50 % eran 18 h 27 min y 105 g). Estimado: **7 h 21 min, 57 g, 18,74 m**. Aprendizaje: con este perfil la Ender gasta ~2 m de filamento por hora; el tiempo depende del plástico, no del tamaño de la pieza.
- **2026-12-20** — Creado **«TPU · topes · v1»** (copia de «TPU GRILON3» + cambios) para `table_corner.stl` (tope de esquina de mueble, 46,6×46,6×35 mm, 23 cm³). Filamento: Grilon3 SimpliFlex naranja 1,75 mm, etiqueta 220–240 °C, cama ambiente. Material en Cura: «Generic TPU» (`generic_tpu_175`; el id `generic_tpu_175_creality_ender3` no existe y Cura rechaza la máquina).
  | Ajuste | TPU GRILON3 | TPU · topes · v1 |
  |---|---|---|
  | Hotend | 240 °C | **230 °C** (centro de la etiqueta) |
  | Cama | 45 °C (1.ª 42) | 45 °C (1.ª 42), se mantiene por adherencia aunque la etiqueta dice ambiente |
  | Velocidad | 39 mm/s | **25 mm/s** (1.ª capa 15) |
  | Retracción | 0,9 mm a 24 | **0,8 mm a 25** (Sprite Pro es directo) |
  | Paredes / relleno | 4 / 45 % gyroid | **3 / 20 % gyroid** (que amortigüe) |
  | Soportes | árbol | **no** |
  | Ventilador / capa | 30 % / 0,24 | igual |
  Pendiente: tiempo real al cortar (lo hace Nicolás) y resultado de la pieza.
- **2026-12-20** — Orden de perfiles (pedido de Nicolás: perfiles por material y uso, nunca por pieza):
  - «TPU · topes · v1» renombrado a **«TPU · v1»**, el perfil general de TPU (Grilon3 SimpliFlex 95A). «TPU GRILON3» retirado: sus archivos están en `cura/perfiles/retirados/`. Archivos de «TPU · v1» en `cura/perfiles/tpu-v1/`.
  - «TPU · v1»: **240 °C** (lo que usaban los G-code «TPUCal» que funcionaron) · cama 45/42 · capa 0,20 (1.ª 0,24) · 25 mm/s, pared externa 15, internas 25, viaje 120 · retracción 0,8 mm a 25 · 3 paredes · 15 % gyroid · ventilador 30 % · sin soportes · skirt.
  - Ajustes propios de la pieza: se ponen al cortar y se anotan aquí, no en el perfil. Para `table_corner.stl` (tope para proteger la cabeza de un niño): **2 paredes y 12 % gyroid**, para que sea blando y flexible. El gyroid se comprime parejo y el TPU no se quiebra. Después de imprimir hay que limpiar los ajustes sueltos (flecha de reinicio) para que no se arrastren al próximo corte.
  - Nombre de archivo: plugin propio `PrefijoMaterial` (copia en `cura/plugins/`). Antepone el tipo de material en mayúsculas al nombre del trabajo, por ejemplo `TPU_table_corner`, igual que la convención que ya se usaba en la SD. Verificado en el log de Cura.
  - Post-procesado: el ícono con «1» en Cura es el script de miniatura de MRiscoC («Professional Firmware support», JPEG 180×180, ≤15 KB), activado el 19-dic. Los G-code anteriores no traen miniatura; de ahí salía «Thumbnail not found».
  - Otros perfiles que siguen en Cura, sin revisar: PETG MEC Calibrado, PETG · mecánico · v1, PTEG, GRILON (PLA+), PPLA HATCHBOX, Polyterra PLA, Nylon Carbon, ender-3-v-2-95-a-t.
- **2026-12-20** — Micro SD «ENDER»: 8 GB, FAT32, bloques de 4 KB; formato y tamaño correctos. Respaldo completo en el Mac (`Impresión 3D/Respaldo SD ENDER 2026-12-20/`, 60 archivos, sumas SHA-1 verificadas). De 57 G-code, solo 3 traían `M420 S1` (malla): MOUNT1, MOUNT2 y base_angulada_ducha. Se borró todo lo demás (G-code sin malla, MOUNT1 con el perfil viejo, el firmware .bin ya instalado y los archivos `._` de macOS). En la SD quedan `PETG_base_angulada_ducha.gcode` y `PETG_mount_osmo_nano.gcode` (ex MOUNT2). Ninguno trae miniatura.
- **2026-12-20** — Resultado del 1.er tope TPU (`table_corner`, 2 paredes, 12 % gyroid, 240 °C): **blando, con rebote, consistencia perfecta** para proteger (Nicolás). Detalles: poros en los primeros 2–3 mm por filamento todavía húmedo; agujeritos en el techo (solo 0,84 mm sobre 12 % de relleno); rayas de boquilla en las caras internas (viajes sin z-hop); línea blanca entre líneas de la 1.ª capa. Nicolás subió a 241 y luego 242 °C: extrusión menos forzada y mejor 1.ª capa.
  - «TPU · v1» actualizado: **243 °C** (decisión de Nicolás; él lo baja si hace falta) · **techo 1,2 mm** (6 capas de 0,20) · **z-hop 0,3 mm en todos los viajes**. Archivos en `cura/perfiles/tpu-v1/`.
  - Tanda nocturna: 4 topes cargados en Cura con el perfil nuevo + 2 paredes / 12 % (ajustes de la pieza). Falta cortar y guardar: el Mac estaba bloqueado.
- **2026-12-20** — Nombre de archivo con cantidad (pedido de Nicolás): `PrefijoMaterial` v1.1 agrega `_xN` cuando hay más de una pieza en la cama (`TPU_table_corner`, `TPU_table_corner_x4`). Con una pieza va solo el nombre. Verificado en el log de Cura al cargar 1 a 4 copias. Error corregido en el camino: `UM.Signal` guarda las funciones con referencia débil, así que hay que retenerlas en `self` o se pierden.
- **2026-12-20** — Miniatura que no aparece en la pantalla (foto de Nicolás: se ve el cuadro con tiempo, filamento, capa y volumen, pero sin imagen ni mensaje de error).
  - El firmware compilado trae `HAS_GCODE_PREVIEW 1` (`PROUI_EX`). El lector está en `libproui.a` (código cerrado); sus textos son «thumbnail begin», «jpg begin», «Invalid Thumbnail Size», «Thumbnail is not JPEG» y «Thumbnail not found».
  - El log de Cura confirma que el script generó la miniatura (180×180, JPEG) al guardar `TPU_table_corner` a las 17:26. Como no salió ningún mensaje de error, el firmware la aceptó y lo más probable es que la pantalla no la dibuje.
  - Según `display assets/readme.md` de MRiscoC, las pantallas DACAI y TJC necesitan actualizar su propio firmware para mostrar la vista previa; la DWIN original la muestra sin actualizar. Falta saber qué pantalla tiene esta Ender (etiqueta en la placa de la pantalla).
  - Dato aparte: a las 17:28 Cura guardó una segunda copia en una tarjeta llamada «NO NAME», distinta de «ENDER».
- **2026-12-22** — `bumper-iphone16promax-v2.stl` (84×170×14,5 mm, TPU Grilon3 SimpliFlex) **detenido al 18 %**: se soltó adelante a la derecha. Causa probable en el corte: «TPU · v1» usa **skirt**, así que la pieza no tenía brim (la falda iba a 6,9 mm). Se imprimió a 243 °C, cama 45 °C (1.ª capa 42), ventilador 30 %, 2 paredes.
  - Nuevo corte `TPU_bumper-iphone16promax-v2_brim.gcode` (en el Mac, `Impresión 3D/Gcode/`), sin tocar el perfil. Ajustes de la pieza, sobre «TPU · v1»:
    | Ajuste | TPU · v1 | Este corte |
    |---|---|---|
    | Adherencia | skirt | **brim 8 mm, por dentro y por fuera, distancia 0** |
    | Hotend | 243 °C | **230 °C** (pedido de Nicolás; con 241–243 °C salió bien el tope) |
    | Cama | 45 °C (1.ª 42) | **55 °C** (también la 1.ª) |
    | Paredes | 3 | **2** |
    | Ventilador | 30 %, en rampa desde la 2.ª capa | **apagado las 3 primeras capas**, después 30 % |
    Igual que el perfil: 1.ª capa 15 mm/s, gyroid 15 %, sin soportes.
  - Verificado en el G-code: `G28` → `M420 S1`; brim a un ancho de línea (0,48 mm) de la pared, por dentro y por fuera; 230/55 °C en toda la pieza. Estimado: **3 h 38 min, 6,04 m**. Reemplazado por el corte de 0,28 mm (abajo); no se subió a la SD.
  - Aprendizaje: Cura sube el ventilador en rampa hasta `cool_fan_full_layer` (10 % en la 2.ª capa, 20 % en la 3.ª). Para apagarlo del todo hay que quitar esos `M106` del G-code.
  - Aprendizaje: sí se puede laminar sin tocar el Cura abierto, con una segunda instancia que usa una copia de la configuración (`HOME` y `CFFIXED_USER_HOME` apuntando a la copia) y un plugin temporal. Repitió el corte de Nicolás con el mismo tiempo exacto (12196 s).
- **2026-12-22** — Corte vigente del bumper: `TPU_bumper-iphone16promax-v2_brim_0.28.gcode`. Igual al anterior salvo **capa 0,28 mm** (1.ª capa sigue en 0,24) y **242 °C** (decisión de Nicolás). Estimado: **2 h 47 min, 6,11 m**. Verificado: `G28` → `M420 S1`, 242/55 °C desde la 1.ª capa, brim a 0,48 mm de la pared por ambos lados, sin ventilador en las 3 primeras capas. Comparado por alturas con el de 0,20: no se pierde ningún detalle, solo cambian escalones en décimas.
  - Subido por USB a la SD con su nombre largo (2.922.568 bytes, 0 errores; corto `TPU_B~25.GCO`). El protocolo binario de Marlin acepta nombres largos con puntos. **Impresión iniciada el 2026-12-22 a las 18:15** desde la SD, por USB.
  - **Resultado: terminó completo** (retirado de la placa antes de las 21:24). El brim quedó muy pegado en unos tramos y se soltó fácil en otros (Nicolás; falta saber en cuáles).
  - Lectura con los datos, sin confirmar: el brim llegaba a Y 208 y la malla solo mide hasta Y 188, así que los últimos 20 mm de atrás iban sin medir; y su borde derecho (X 165) cae en la bajada hacia la columna X≈175. El Z offset (−3,32) es parejo en toda la cama y no explica diferencias por tramos.
  - Pato elegido: `TPU_Ahiru_duck_7cm_brim_0.28.gcode`. Su primera capa va de X 84 a 151 y de Y 59 a 166, dentro de la malla y lejos de esa columna.
    Copiado a la SD «ENDER» desde el Mac el 2026-12-22 a las 21:28 (17.938.644 bytes, idéntico al original tras remontar la tarjeta). Sin iniciar.
- **2026-12-22** — Patitos en TPU, laminados y sin imprimir. Modelos: Ahiru Duck (Printables 83754, de Jangy, CC BY) y `Rubber_Duck-v2.stl`, ambos a 7 cm de alto. Sobre «TPU · v1»: 242 °C, cama 55 °C, 2 paredes, gyroid 12 %, brim 8 mm sin separación, ventilador apagado las 3 primeras capas, soporte **normal** solo bajo el pico (bloqueadores en el resto).
  | Archivo | Tiempo | Filamento |
  |---|---|---|
  | `TPU_Ahiru_duck_7cm_brim_0.20.gcode` | 10 h 28 min | 20,2 m · 59 g |
  | `TPU_Ahiru_duck_7cm_brim_0.28.gcode` | 8 h 16 min | 21,3 m · 62 g |
  | `TPU_Rubber_Duck-v2_7cm_brim_0.20.gcode` | 6 h 23 min | 11,9 m · 35 g |
  | `TPU_Rubber_Duck-v2_7cm_brim_0.28.gcode` | 5 h 1 min | 12,5 m · 37 g |
  - Aprendizaje: el soporte en árbol de «TPU · v1» no genera nada si se limita con bloqueadores grandes, porque no puede atravesarlos. Con soporte normal sí funciona.
- **2026-12-23** — Pato `TPU_Ahiru_duck_7cm_brim_0.28.gcode`: **terminó bien** (Nicolás).
- **2026-12-23** — Brim de la v2: se soltó **atrás a la derecha** (Nicolás). Calza con la lectura del 22-dic: brim hasta Y 208, fuera de la malla (Y 188), y borde derecho en X 165.
- **2026-12-23** — Corte `TPU_bumper-iphone16promax-v3_brim_0.28.gcode` (82,2×165,0×14,5 mm). Mismos ajustes de la v2 (242/55 °C, 0,28 mm, giroide 15 %, brim 8 mm, sin soportes, sin ventilador las 3 primeras capas) con **3 paredes** en vez de 2. Estimado de Cura: **2 h 48 min, 7,05 m, 21 g**.
  - Centrado en X 80, Y 99 y no en el centro de la cama: el brim va de X 33 a 127 y de Y 11 a 187, entero dentro de la malla (Y 10–188) y a 48 mm de la columna X≈175. Queda 1 mm de margen a lo largo: con brim de 8 mm no cabe una pieza más larga.
  - Verificado: `G28` → `M420 S1`. Copiado a la SD «ENDER» (3.156.440 bytes, idéntico tras remontar). Sin iniciar.
- **2026-12-23** — Cenicero `Ash_Tray_v1.stl` en PETG: `PETG_Ash_Tray_v1.gcode` (80×92×35 mm). «PETG · mecánico · v1» + ajustes de la pieza: **4 paredes, 15 % gyroid** (como la base de ducha). 252/75 °C, capa 0,20, brim 4 mm con separación 0,1, sin soportes (no tiene voladizos). Estimado: **6 h 1 min, 15,9 m, 49 g**.
  - El STL viene acostado: se giró 90° en X para que apoye en su base.
  - Centrado en X 100, Y 99: el brim va de X 56 a 144 y de Y 49 a 149, dentro de la malla y a 31 mm de la columna X≈175. Verificado: `G28` → `M420 S1`.
  - Control de la copia aislada de Cura con PETG: la base de ducha dio 26.367 s y 18,75 m; el corte de Nicolás del 19-dic, 26.469 s y 18,74 m.
  - Subido por USB (6.910.124 bytes, tamaño verificado). **Impresión iniciada el 2026-12-23 a las 12:08** desde la SD, por USB.
- **2026-12-23** — Dos subidas por USB se cortaron (70 % y 30 %). La de 12:08 usó un script corregido, [subir-gcode-usb.py](../impresoras/ender-3-v2/scripts/subir-gcode-usb.py), y no necesitó reenvíos.
  - Causa probable: una confirmación llega incompleta o repetida y `MarlinBinaryProtocol.py` aborta en vez de reenviar. El script nuevo ignora esa confirmación y reenvía el bloque.
  - **Efecto colateral:** si la copia queda abierta 10 s sin datos, el firmware la aborta y borra `card.filename`, que puede ser **otro archivo**. Tras el primer corte desapareció `PETG_base_angulada_ducha.gcode` de la SD y quedó la copia incompleta. El script nuevo cierra el archivo si algo falla.
  - `PETG_base_angulada_ducha.gcode` **no se repone** en la SD: la base ya está impresa e instalada (Nicolás). El respaldo sigue en el Mac.
- **2026-12-23** — Bumper v3 (`TPU_bumper-iphone16promax-v3_brim_0.28.gcode`): **impreso y en uso**, antes del cenicero (Nicolás).
- **2026-12-23** — Cenicero: salió de la cama antes de las 18:45. Falta anotar cómo quedó y si el brim aguantó atrás a la derecha.
- **2026-12-23** — Corte `PETG_lamparitas_tapas_x15.gcode`: 15 piezas en una cama. **Descartado** (Nicolás: en PETG solo lo necesario para los regalos).
  - Piezas: 4 de las lamparitas (`mama_base`, `mama_tapa_matriz`, `papa_base`, `papa_tapa_mastil`), 9 tapas de bolita, 1 tapa Coloso y 1 mini mosquetón.
  - «PETG · mecánico · v1» + ajustes de la pieza: **capa 0,24, 4 paredes, 15 % gyroid**. 252/75 °C, brim 4 mm con separación 0,1, sin soportes (solo puentes cortos). Verificado: `G28` → `M420 S1`.
  - Estimado de Cura: **10 h 36 min, 30,7 m, 94 g**. A 0,28 son 9 h 21 min.
  - Solo las 4 piezas de las lamparitas: 11 h 34 min a 0,20 y 8 h 37 min a 0,28. Las paredes son delgadas y salen casi macizas, por eso las 6 h del plan no alcanzaban.
  - El trebuchet de 28 mm (Printables 1283139) no cabe entero en la malla: el brazo mide 200 mm y los 2 marcos 165×55×117 mm.
- **2026-12-23** — Corte vigente: `PETG_lamparitas_x4.gcode`, solo las 4 piezas de las lamparitas, con los mismos ajustes (capa 0,24). Estimado: **9 h 46 min, 29,0 m, 88 g**. Verificado: `G28` → `M420 S1`, 252/75 °C, brim dentro de la malla (X 13–160, Y 26–172). Sin iniciar.
  - PETG disponible: 200–300 g, estimado por Nicolás sin pesar.
  - Trebuchet: pasa a **PLA** (Nicolás). Calculado con el perfil de PETG, 2 paredes y 0,28: 15 h, 122 g. Falta cortarlo con el perfil de PLA.
- **2026-12-23** — `PETG_lamparitas_x4.gcode` **iniciado a mano desde la SD cerca de las 19:00** (Nicolás). A las 19:10, primera capa con 2 anillos listos y bien pegados. Término estimado: 4:50. No abrir el USB mientras imprime.
- **2026-12-23** — El trebuchet se cambia por una **presa de escalada** en PETG (Nicolás). Elegida: `sample_crimp_6` («incut mini jug») de [Not Enough Crimps](https://www.printables.com/model/681106-not-enough-crimps-sample-pack-climbing-holds), de BMO_FUSE, CC BY-NC-ND. 115×79×34 mm. Orificio de 10,65 mm (perno M10 o 3/8") y otro de 6 mm para tornillo. Sin iniciar.
  - El autor pide 6 paredes, 30 % de relleno o más, piel rugosa (fuzzy skin 0,3 mm), sin soportes y no apretar de más el perno. Él usó una Ender 3 Pro.
  | Corte (40 % gyroid, piel rugosa) | Tiempo | PETG |
  |---|---|---|
  | Boquilla 0,4, capa 0,24, 6 paredes | 14 h 2 min | 101 g |
  | **Boquilla 0,6, capa 0,32, 4 paredes** | **7 h 25 min** | **101 g** |
  | `sample_crimp_8` (99×48×30 mm), boquilla 0,4 | 5 h 47 min | 41 g |
- **Boquillas:** Nicolás tiene un kit oficial de Creality para filamentos abrasivos con varios diámetros. Falta leer las medidas grabadas. Cura está configurado con 0,4.
- **2026-12-23** — Presa: el muro **no tiene T-nuts M10; solo tornillos directo al muro** (Nicolás). El corte de la mini jarra no se imprime como está: hay que revisar los anclajes. `sample_crimp_6` trae 1 orificio M10 y 1 de tornillo (6 mm), a 66 mm entre sí; `sample_crimp_8` trae 2 de tornillo y ninguno M10.
  - Plan de Nicolás: analizar las zonas de esfuerzo con una skill que va a enviar y con eso definir los puntos de anclaje.
  - Pendiente: material y grosor del muro, tornillos, medidas de las boquillas y peso del rollo de PETG al terminar las lamparitas. Si no alcanza, hay otro filamento parecido (por identificar) o se compra PETG de otro color.
  - Skill de esfuerzos: Nicolás no la encontró. Candidatas vistas, sin instalar ni probar: [Topopt](https://mcpmarket.com/server/topopt) (aligera STL), [MakerSim](https://mcpmarket.com/server/makersim) (esfuerzos en STL) y [Strecs3D](https://github.com/tomohiron907/Strecs3D) (relleno variable, requiere un análisis previo). En pausa hasta terminar las lamparitas.
- **2026-12-24** — A las 7:06 Nicolás avisa que la Ender está libre para más PETG. Falta anotar cómo quedaron las lamparitas y pesar el rollo.
- **2026-12-24** — Corte `PETG_tapas_bolita_x9.gcode`: 9 tapas de bolita (9,1×9,1×9,7 mm). «PETG · mecánico · v1» + capa 0,24, 4 paredes, giroide 15 %. Estimado de Cura: **32 min, 1,07 m, 3,3 g**. Sin iniciar.
  - Verificado: `G28` → `M420 S1`, 252/75 °C, extrusión de la pieza y el brim en X 67–123, Y 71–127, dentro de la malla. Copia idéntica al corte.
- **2026-12-24** — Pelota de TPU para regalo: sin cortar. El modelo elegido ([TPU or Flex Ball](https://www.printables.com/model/798001-tpu-or-flex-ball)) tiene ranuras abiertas. Falta elegir entre ese y una pelota cerrada de 8 cm.
- **2026-12-24** — `PETG_tapas_bolita_x9.gcode` subido por USB (2.360.062 bytes, completo, ningún archivo desaparecido) e **iniciado a las 7:15** con OK de Nicolás. Término estimado: cerca de las 7:55.
  - La lectura posterior falló: al abrir el puerto, `termios.error (22, Invalid argument)` dos veces seguidas. Causa desconocida. No se insistió para no arriesgar un reinicio; la primera capa queda sin verificar por USB.
  - A las 7:20 Nicolás avisó que **la fuente estaba apagada**: la placa vivía del USB, así que la cama no calentaba, y el puerto se cortó al encenderla. **Reiniciada a las 7:22**; la cama subió de 27 a 73 °C en 3 min. Término estimado: cerca de las 8:00. Aprendizaje: aceptar `M24` no basta; hay que ver subir la temperatura antes de darla por iniciada.
- **2026-12-24** — Nombres (Nicolás): `x9.stl` y `CE3E3V2_x9` no sirven. Regla vigente: **MATERIAL_pieza[_xN]**, también en el objeto y el trabajo dentro de Cura. El Cura aislado no tenía `PrefijoMaterial`; ya está instalado y el trabajo salió como `PETG_tapa_bolita_x9`.
- **2026-12-24** — Lamparitas (`PETG_lamparitas_x4`) terminadas, con detalles según Nicolás. Tapa `mama_tapa_matriz`: cara de arriba áspera junto a la muesca, un arco del brim con las líneas separadas. En un cuerpo cilíndrico, un arco del brim despegado (el brim va a 0,1 mm de la pieza a propósito).
  - La muesca quedó a la **derecha, X 140–156, Y 59** (brim hasta X 160): ahí empieza el escalón de la malla y está su punto más alto (+0,113 en X 150, Y 54).
  - Malla a 75 °C: esquinas −0,013 / −0,054 / −0,011 / −0,036 (diferencia **0,04 mm**): **las perillas no lo corrigen**. El escalón X 150→174 es de **0,10–0,16 mm en las 9 filas**.
  - Fade en 0: la malla compensa en toda la altura, así que no es un corte de fade. Placa de la tapa: 2,4 mm macizos (10 capas al 100 %), ventilador 40 %, flujo 100,5 %. Las retracciones se reparten parejo entre izquierda y derecha: el corte no explica por sí solo un lado peor.
  - Hipótesis por probar: el escalón viene del carro o del riel X y no de la cama. La sonda va 31,4 mm a la izquierda de la boquilla, así que al medir X 174 el carro está en X 205; en ese caso la malla corregiría en el lugar equivocado.
  - Mientras tanto: piezas y brim con X menor que 145.
- **2026-12-24** — Plan de Nicolás al terminar las tapas: sacarlas, Tramming Wizard y malla nueva. Según el código fuente de MRiscoC-20260106: `G35` no está activado; el asistente está en Preparar → Recorrido Cama → Tramming Wizard, y por USB es `C35`. Usa la sonda en las esquinas de la malla (X 10/197, Y 10/188), tolerancia 0,05 mm. No calienta la cama por su cuenta: hay que ponerla a 75 °C antes.
  - Nicolás: siempre ha existido **un pequeño salto cuando la cama va hacia atrás** (eje Y). En 3 mallas (la previa y la de 55 °C del 22-dic, y la de 75 °C del 23-dic) no hay quiebre entre filas de Y: el promedio cambia como máximo 0,03 mm de una a otra. El escalón X 150→174 sí está en las 3. Serían dos cosas distintas.
  - **Punto 58 de la sonda** (falló el 22 y el 23-dic): calculado con el código del firmware, sin verlo en la impresora, es **X 33, Y 188**, la fila de más atrás. Al medirla, la boquilla está en Y 228 de 230: la cama va casi al tope hacia adelante. Cuando un punto falla, el firmware rellena su valor con un cálculo.
  - Orden de revisión: primero la cama (ruedas, excéntricas, ranura, correa), después el carro X.
- **2026-12-24** — Cambio de orden (Nicolás): primero los regalos en PLA. La pelota de TPU queda para después y las piezas negras de las lamparitas sirven, no se repiten.
- **2026-12-24** — Cortes en PLA, sin iniciar. Modelos: [catapulta print-in-place](https://www.printables.com/model/796686-print-in-place-pop-up-catapult) (Windrose) y [llavero Alas de la Libertad](https://www.printables.com/model/741934-wings-of-freedom-keychain) (Matěj Hošek, CC BY-SA), en 1 color.
  | Archivo | Tiempo de Cura | PLA |
  |---|---|---|
  | **`PLA_catapulta_y_llavero.gcode`** | **4 h 35 min** | 12,1 m · 36 g |
  | `PLA_catapulta.gcode` | 4 h 2 min | 10,6 m · 32 g |
  - Base «GRILON+» (219/63 °C, ventilador 100 %) con ajustes de la pieza: capa 0,20, 2 paredes, giroide 25 % (el autor pide 25 % en el brazo), flujo 100 %, sin soportes, 1.ª capa −0,2 mm en horizontal para no soldar las bisagras.
  - **Falda y no brim:** con brim, Cura rellena los huecos entre las piezas móviles y une las bisagras.
  - Verificado: `G28` → `M420 S1`; piezas en X 22–138, falda en X 14–146, Y 22–176, fuera del escalón. Copias idénticas al corte.
- **2026-12-24** — Las 9 tapas de PETG salieron (Nicolás). El brim quedó muy pegado a la pieza y poco a la cama; las de adelante se pegaron más que las de atrás. Desde ahora, **brim sin separación** (0).
- **2026-12-24** — Esquinas medidas por USB con la cama a 63 °C (`G30`, 4 pasadas): adelante izq. −0,09, adelante der. −0,12, atrás der. −0,08, atrás izq. −0,08, centro +0,03. Entre esquinas hay 0,04 mm: **no se giran perillas**.
  - El centro queda 0,12 mm sobre las esquinas; en la malla guardada, a 75 °C, eran 0,06. La malla guardada no representa bien la cama a 63 °C. Medir de nuevo queda a decisión de Nicolás.
  - `C35` respondió «ok» en segundos, sin medir: el asistente no corrió por USB.
- **2026-12-24** — PLA: el referente es el perfil **«GRILON+»**, que daba buen resultado (Nicolás; falta que confirme el rollo). Es también el de PLA más usado en el respaldo de la SD: 219/63 °C, capa 0,24. Los dos cortes se rehicieron respetándolo y reemplazan a los de la tabla anterior:
  | Archivo | Tiempo de Cura | PLA |
  |---|---|---|
  | **`PLA_catapulta_y_llavero.gcode`** | **3 h 59 min** | 11,8 m · 35 g |
  | `PLA_catapulta.gcode` | 3 h 29 min | 10,3 m · 31 g |
  - Del perfil: capa 0,24 (1.ª 0,20), flujo 102 %, 72 mm/s, 2 paredes, 4 capas arriba y abajo. Propio de la pieza: giroide 25 %, falda y 1.ª capa −0,2 mm en horizontal. Verificado: `G28` → `M420 S1`, falda en X 14–146.
- **2026-12-24** — Malla nueva a **63 °C** (ranura 0; la de ayer queda en la ranura 1). Rango 0,17 mm; 0,14 en X 10–150. El escalón X 150→174 sigue: 0,08–0,14 mm. Falló otra vez el punto 58 en la secuencia, pero medido suelto respondió 2 de 2 veces (−0,035, contra −0,023 calculado).
- **2026-12-24** — `PLA_catapulta_y_llavero.gcode` **iniciado a las 9:00** desde la SD (Nicolás): PLA+, cable USB nuevo, purga de 100 mm a 230 °C en X 0 / Y 0, en el aire. Término estimado: cerca de las 13:05.
- **2026-12-24** — **Límites que no calzan** (pregunta de Nicolás). Nada cambiado todavía.
  | Parte | X | Y |
  |---|---|---|
  | Cura (volumen) | 0–235 | 0–235 (Cura bloquea 9,5 mm adelante y atrás) |
  | Firmware (tope por software) | 0–230 | 0–230 |
  | Malla medida | 10–197 | 10–188 |
  | Final del G-code | 0 | **235**, recortado a 230 |
  - Comprobado: fuera de la malla el firmware **extrapola** la última celda, no deja la altura en 0. Con la malla de hoy eso suma hasta 0,11 mm atrás y 0,09 a la derecha. La malla cubre el 63 % del área. La sonda no puede pasar de X 198,6 / Y 189,6 con los topes actuales.
  - Comprobado: pasos X/Y en **81,2** (de fábrica, 80). Y 230 son 18.676 pasos, es decir, **233,45 mm si la mecánica es de 80 pasos/mm**, más que los 231 que el firmware indica como límite físico. Hipótesis: por eso la cama suena forzada al final.
  - Por hacer con la impresora libre: medir el recorrido a mano con motores sueltos y comprobar 200 mm ordenados contra 200 mm reales, en X y en Y.
- **2026-12-24** — `PLA_catapulta_y_llavero.gcode`: **terminó muy bien** (Nicolás). La pieza ya está fuera de la cama. PLA restante: más de la mitad de lo que había antes, sin pesar.
- **2026-12-24** — Siguiente cama en PLA, en preparación: 1 catapulta (796686) y, en vez de otro llavero de alas, 3 cosas de Shingeki. Candidatos, sin descargar: [llavero Titán Colosal](https://www.printables.com/model/720699-colossal-titan-keychain) (Adudewhoprints567, CC BY-SA), [llave de Grisha](https://www.printables.com/model/266697-attack-on-titan-key) (asier lara trigo, CC BY) y [marcapáginas](https://www.printables.com/model/761938-attack-on-titan-bookmark) (Pumpkin, CC BY). El llavero va del tamaño del anterior (40 × 54,5 × 3 mm).
- **2026-12-24** — Límites: los topes se cambian sin reinstalar el firmware, con `C101` (recorrido), `C102` (cama) y `C29` (malla), más `M500` y reinicio ([wiki de MRiscoC](https://github.com/mriscoc/Ender3V2S1/wiki/Custom-C-gcodes)). Falta la medida a mano. La placa quedó en Y 230 (18.676 pasos).
- **2026-12-24** — En cola tras la cama de PLA: organizador de controles en PETG, [Modern Remote Control Holder](https://makerworld.com/es/models/547497-modern-remote-control-holder-remote-caddy) (Deltaprints, CC BY-NC-ND). El autor indica 123 g y 2 h en una Bambu: 0,28 mm, 2 paredes, 5 %. Falta descargarlo (MakerWorld pide sesión) y ver si cabe en la malla nueva. Viene otro rollo de PETG en camino.
- **2026-12-24** — Recorrido de la cama con 2 fotos de Nicolás (cámara fija, regla apoyada junto a la placa): **231,9 mm** entre atrás y adelante, ±0,5 mm si la regla no se corrió. Falta confirmar que las fotos son en el clic de atrás y en el tope de adelante. Y 230 a 81,2 pasos/mm serían 233,45 mm si la mecánica es de 80: 1,5 mm más que lo medido. Calza con la hipótesis del golpe al final; falta la prueba de 200 mm.
- **2026-12-24** — Recorrido del carro X con 2 fotos de Nicolás (regla junto a la barra): **unos 26–28 cm**, estimado porque el cabezal está más alto que la regla. Es más que los 230 configurados y que los 248 que el firmware da como límite de fábrica. Propuesta, sin aplicar: subir el tope de X a 245, para que la sonda llegue a X 213 en vez de 198, después de probarlo despacio.
- **2026-12-24** — **Corrección de la cama, aplicada y guardada** (`M500`). Prueba de Y con cama y regla fotografiadas: 200 mm ordenados fueron **unos 202,6 mm reales**. La mecánica es de 80 pasos/mm.
  | | Antes | Ahora |
  |---|---|---|
  | Pasos X/Y | 81,2 | **80** |
  | Tope Y | 230 (unos 233 mm reales; el recorrido es de 231,9) | **228** |
  | Tope X | 230 (unos 233 mm reales) | **232** |
  | Malla | X 10–197, Y 10–188 | **X 10–200, Y 10–185** |
  | Cura (máquina «Creality Ender-3 / Ender-3 v2») | 235 × 235, final en Y 235 | **230 × 228, final en Y 200** |
  - En X no se hizo la prueba de 200 mm: el 80 se supuso por ser la misma mecánica. Falta comprobarlo con la catapulta de la mañana (ancho cerca de 62,1 mm si X también iba pasado; 61,2 si no).
  - **X 243 choca con el tope** (Nicolás lo oyó): no pasar de 232.
  - Piezas impresas antes de hoy: salieron un 1,5 % más largas en Y.
- **2026-12-24** — Esquinas a 63 °C: diferencia de 0,03–0,04 mm; no se giran perillas. La primera malla nueva (16:30) se descartó: bordes 0,15 mm más altos que el centro, al revés del sondeo directo, probablemente porque la cama no estaba estable. Aprendizaje: dejar la cama unos 25 min caliente y contrastar la malla con las esquinas.
- **2026-12-24** — **Malla vigente** (16:48, ranura 0): rango 0,196 mm, calza con las esquinas a 0,03 mm. [Valores](../impresoras/ender-3-v2/malla-2026-12-24-63C.txt). La de la mañana quedó en la ranura 1. El punto 58 volvió a fallar en la secuencia aunque la cama ya no llega al tope: esa no era la causa.
- **2026-12-24** — Corte `PLA_catapulta_y_shingeki.gcode`: catapulta, llavero Titán Colosal (45,7×54,5×4 mm), marcapáginas y llave. GRILON+ con los ajustes de la catapulta anterior. **5 h 6 min, 14,9 m, 44,5 g.** Extrusión en X 13–185, Y 12–179.
  - Brim de 4 mm sin separación modelado solo en las 3 piezas chicas; falda para el conjunto, porque el brim de Cura uniría las bisagras. Líneas del titán engrosadas, tubo de la llave relleno y apoyada plana.
- **2026-12-24** — Organizador de controles (140×140×100 mm), PETG a 0,28, 2 paredes, giroide 5 %: **15 h 53 min, 181 g**, sin soportes. Con macizas de 0,84 mm: 13 h 21 min, 150 g. Quedan entre 110 y 210 g: esperar el rollo nuevo o pesar. **Decidido (24-12, noche):** se imprime el 25-12 con uno de los rollos nuevos de PETG (marca por anotar), en la versión de 181 g. G-code listo, con el final corregido de Y235 a Y200; falta copiarlo a la SD.
- **2026-12-24** — `PLA_catapulta_y_shingeki.gcode` subido por USB (9.756.392 bytes, completo, ningún archivo desaparecido) e **iniciado a las 17:06** con OK de Nicolás: purga de 100 mm a 230 °C en X 0 / Y 0, malla de las 16:48. Término estimado: cerca de las 22:15.
- **2026-12-25** — Cama de PLA (catapulta + 3 piezas) terminada y **bien** según Nicolás. Falta medir el ancho de la catapulta (61,2 mm si el eje X está bien).
- **2026-12-25** — El organizador se pospone (Nicolás). Presa de escalada: usan tornillos **M6 o M8** (Nicolás); el muro lo muestra en un video, por revisar. Orificios medidos en los STL: los de tornillo son de **6,0 mm** en todas las presas (M6 no pasa con holgura: abrir a unos 6,5 mm) y avellanan a 9–11 mm. `sample_crimp_8` y `_5`, `_7`: 2 de tornillo y ninguno grande. `sample_crimp_1`, `_2`, `_3`, `_4` y `_6` traen además uno de 10,5–11 mm, donde M8 entra con unos 2,5 mm de juego. Falta: largo del tornillo, tipo de cabeza y grosor del muro.
- **2026-12-25** — Video del muro: es un muro de boulder armado con paneles, con una **cuadrícula regular de agujeros** y muchas presas con un perno al centro. Parece tener tuercas detrás del panel, lo que no calza con la nota del 23-12 («solo tornillos directo al muro»). Por confirmar: si esos agujeros tienen rosca y de qué medida (M8 o M10). Candidata nueva: `sample_crimp_2` (88×53×22 mm), con un orificio de 11 mm para perno y uno de tornillo que evita que gire.
- **2026-12-25** — Presa, decisiones de Nicolás: **PETG amarillo transparente**; tornillos **M6** en varios orificios, porque el muro tiene agujeros para pernos pero **sin T-nuts**; el gestor del gimnasio dio permiso para probar presas de pie y alguna de mano. Empezar por una de mano: regleta grande con apoyo triangular hacia abajo. Un diseño propio se descartó («no me gustó»): usar uno ya impreso y probado por otros. Candidatas en MakerWorld, todas para tornillo n.º 8 (hay que agrandar a M6): [Basic Crimp paramétrica](https://makerworld.com/en/models/1198738-basic-crimp-climbing-hold-parametric), [Side Vase Collection](https://makerworld.com/en/models/1960278-rock-climbing-holds-side-vase-collection), [Climbing Hold System Set](https://makerworld.com/en/models/945739-climbing-hold-system-set) y [Tension Board 1](https://makerworld.com/en/models/1891908-tension-board-1-hold-set-unofficial).
- **2026-12-25** — Elegida la **Side Vase Collection** (Crag Creation, Standard Digital File License: uso propio, no republicar). De las 6, la **A** (140×81×40 mm, 3 tornillos) de mano y la **D** (88×32×26 mm, 2) de pie. Orificios de 5 a **6,6 mm**, asiento cónico de 13 mm; plástico bajo la cabeza: A 11/17/30 mm, D 7/15 mm. La malla original no cerraba: se rehízo en una grilla de 0,35 mm (desvío mediano 0,2 mm).
  - «PETG · mecánico · v1» + 5 paredes, giroide 30 %, línea 0,40, piel rugosa 0,3 solo por fuera, brim 4 mm sin separación, sin soportes, 252/75 °C.
  | Corte | Tiempo | PETG |
  |---|---|---|
  | A, capa 0,20 | 13 h 21 min | 98 g |
  | **A, capa 0,28** | **9 h 43 min** | **98 g** |
  | A + D, capa 0,20 | 15 h 43 min | 114 g |
  - Listo `PETG_presa_A_mano_M6.gcode` (A, 0,28; final en Y200). Sin iniciar. Falta confirmar tipo de cabeza y largo de los tornillos.
- **2026-12-25** — Plan de Nicolás: imprimir primero las adaptadas a M6 y después 2 o 3 originales sin modificar, con los mismos ajustes, para compararlas en el muro. En el muro hay pernos y tornillos planos y cónicos, y golillas. Las originales llevan tornillo n.º 8 (orificio de 5 mm). Las dos camas quedaron en la SD, sin iniciar:
  | Archivo (capa 0,28) | Presas | Tiempo | PETG |
  |---|---|---|---|
  | `PETG_presas_A_D_M6.gcode` | A y D a M6 | 11 h 26 min | 115 g |
  | `PETG_presas_A_D_E_originales.gcode` | A, D y E originales | 14 h 19 min | 147 g |
- **2026-12-25, 12:49** — **Iniciada** `PETG_presas_A_D_M6.gcode` con el PETG amarillo transparente nuevo (252/75 °C), tras purgar 100 mm. Término estimado: cerca de las 0:20. Falta ver la primera capa.
- **2026-12-26** — `PETG_presas_A_D_M6.gcode` y `PETG_presas_A_D_E_originales.gcode` **terminadas**; las 5 presas están al sol en una prueba (Nicolás). Falta el resultado.
- **2026-12-26** — Listo `PETG_presas_B_C_F_originales.gcode`: las 3 que faltaban de la Side Vase Collection, originales sin modificar y con los mismos ajustes que A/D/E (comparados: ninguna diferencia). Una sola cama: **21 h 53 min, 224 g, 73,4 m**, capa 0,28. Copiada a la SD y verificada idéntica (14:29). Sin iniciar.
  - Medidas: B 39×142×32 mm (2 tornillos), C 43×120×35 (2), F 89×159×52 (3). Solo se giraron en la cama (B 3°, F 180°).
  - Extrusión con brim X 15,4–194,6, Y 11,1–183,4: dentro de la malla (X 10–200, Y 10–185). Final en Y 200.
  - **F** tiene 16,7 cm² de voladizo sobre 55° (la que más tenía hasta ahora, A, 1,7): es el techo de su cavidad, a 12–20 mm de alto. Va sin soportes, igual que las otras y que el archivo del diseñador (aunque a capa 0,12); ahí pueden quedar hilos colgando.
  - PETG amarillo: gastados unos 262 g más purgas; quedan unos 735 g si el rollo partió con 1 kg. Alcanza.
