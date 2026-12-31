# Cómo contribuir a LANDDY .lnd

Gracias por aportar. El formato se congela por partes: lo que entra cambia
para mucha gente, así que se pide calma y una prueba pequeña.

## Antes de abrir un PR

- Un documento, no una idea: escribe el `.lnd` que no puedes escribir hoy tal
  como querrías escribirlo, y prueba que el validador lo rechaza o lo lía.
- **Si es un fallo de seguridad** (un documento inválido que pasa por bueno, un
  firmante que verifica lo que no debe): no abras issue ni PR. Pestaña
  **Security** → **Report a vulnerability**. Ver [SECURITY.md](SECURITY.md).

## Lo que se espera de un PR

1. Rama desde `main`; historial lineal.
2. `python3 tools/pruebas_v12.py` en verde (hoy 40 pruebas).
3. `python3 tools/lnd_check_v12.py --estricto examples/*/*.lnd docs/lnd/*/*.lnd`
   sin errores.
4. **Una prueba que falla antes del cambio.** No se acepta una regla nueva sin
   un caso que la demuestre.
5. **Claves nuevas en los tres léxicos** (`es`/`en`/`zh`) o justificación de por
   qué solo en uno. Colisión con una clave existente = error.
6. Deuda nueva a propósito: `.lnd-baseline` actualizado con fecha, y dicha en
   el PR.

## Lo que no se acepta

- Cambiar un mensaje de diagnóstico para que un documento pase.
- Quitar una regla P0 para desbloquear un caso concreto.
- Tocar el vocabulario canónico `cierto`/`verificado`/`supuesto` sin un
  `@decision` en `docs/lnd/es/SPEC.lnd`.
- Un PR que solo reordena archivos.

## CI

`.github/workflows/lnd-check.yml` corre las pruebas, el validador en modo
estricto y la verificación de firmas. `main` está protegido: PR + 1 aprobación
 CI en verde, sin force-push, sin borrar ramas.

## Licencia

Al contribuir aceptas la licencia Apache-2.0 del repositorio.
