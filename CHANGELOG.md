# Changelog

## 1.2.0-dev · 2026-12-31

- **Validador con trinquete** (`--estricto-nuevo`): `.lnd-baseline` congela los avisos de los archivos heredados (ruta + sha256); solo se perdonan los de un archivo congelado cuyo sha256 **no** cambió. Un error nunca se perdona. Salida JSON con `avisos` separado de `errores`.
- **Severidad explícita** P0 (error, bloquea) / P1 (aviso, bloquea en archivo nuevo) / P2 (sugerencia), documentada en el README.
- **Diagnósticos sin secretos**: `LND-SEC-005` nombra la clave cuyo valor parece secreto, no el valor; el parser elimina caracteres de control, de ancho cero y bidireccionales (`LND-SEC-004`).
- **40 pruebas** en `tools/pruebas_v12.py`, incluidas las del trinquete (congelado, congelado-tocado, nuevo-con-deuda).
- **Política de seguridad y contribución**: `SECURITY.md` (reporte privado, aviso publicado tras el arreglo), `CONTRIBUTING.md`, plantillas de issue y PR, CODEOWNERS, Dependabot.
- `main` protegida: PR + 1 aprobación + CI en verde, historial lineal, sin force-push ni borrado de ramas.

## 0.9.2 · 2026-10-20

First public release of the repository.

- Specification 1.2 in en, es and zh-CN (`spec/`, with `.lnd` sources in `docs/lnd/`).
- Reserved words in es, en and zh in `tools/keywords.json` (zh-CN is provisional).
- Minimal parser `tools/lnd_parse.py`: normalized JSON tree, the same for all three key languages.
- Validator `tools/lnd_check_v12.py` (short name `tools/lnd_check.py`) and key converter `tools/lnd_keys.py` with `--verificar` round trip.
- Unit tests `tools/pruebas_v12.py` and a GitHub Actions workflow that runs them.
- Examples in es, en and zh-CN.
