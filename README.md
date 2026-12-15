# 3DLabs

Laboratorio de impresión 3D de Nicolás, llevado junto a Claude: administrar, mantener, reparar, mejorar y adaptar las impresoras.

| Impresora | Tipo | Ficha |
|---|---|---|
| Creality Ender-3 V2 (CR-Touch, Sprite Pro) | FDM | [ficha](impresoras/ender-3-v2/ficha.md) |
| Phrozen Sonic Mini 8K S | Resina | [ficha](impresoras/sonic-mini-8k-s/ficha.md) |
| Phrozen Sonic Mini 4K | Resina | [ficha](impresoras/sonic-mini-4k/ficha.md) |

## Cómo se trabaja
- **Fichas** (`impresoras/*/ficha.md`): el estado vigente de cada máquina. Se actualizan con cada medición o cambio.
- **Hilos** (`hilos/`): un archivo por tema, con objetivo, bitácora fechada y próximo paso. Se abre un hilo por tema y no se mezclan.
- **Cura** (`cura/`): perfiles exportados y qué cambia entre uno y otro.
- Nada se cambia en una impresora sin el sí de Nicolás; todo cambio queda en la bitácora del hilo.

## Hilos
| N.º | Hilo | Estado |
|---|---|---|
| 001 | [Ender · nivelación y malla UBL](hilos/001-ender-nivelacion-malla.md) | en curso |
| 002 | [Ender · falla sobre 10 cm](hilos/002-ender-falla-10cm.md) | abierto |
| 003 | [Ender · firmware MRiscoC 20260106 (junction deviation)](hilos/003-ender-firmware.md) | en curso |
| 004 | [Cura · perfiles ordenados y ventilador de capa](hilos/004-cura-perfiles-ventilador.md) | abierto |
| 005 | [Sonic Mini 8K S · exposición resina Creality Std Plus](hilos/005-sonic8k-resina.md) | abierto |
| 006 | [Sonic Mini 4K · puesta al día](hilos/006-sonic4k.md) | abierto |
