# Cambios

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/); versiones según
[SemVer](https://semver.org/lang/es/).

## Sin publicar

## [0.1.0] — 2026-12-01

Primera versión.

- Cuatro skills en formato Agent Skills: `consulta-fiscal-mx`, `explicar-un-cfdi`, `contar-un-plazo-fiscal` y
  `revisar-proveedores-69b`, cada una con procedimiento, formato de respuesta, ejemplo y límites.
- Plugin `fiscal-mx` y marketplace `cumplida` de Claude Code, con la Biblioteca fiscal de Cumplida (remota) y
  herramientas-fiscales-mcp 0.1.0 (local) en `.mcp.json`.
- `paquetes/` con un ZIP por skill para subir a claude.ai.
- `evals/` con dos o tres casos por skill, escritos y sin correr.
- `herramientas/validar.py` y `herramientas/empaquetar.py`, y su CI.
