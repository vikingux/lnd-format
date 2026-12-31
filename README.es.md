<p align="center">
  <img src="assets/paquidermus-logo-800.png" alt="Paquito, el elefante de Paquidermus, dentro de un hexágono, con el texto Paquidermus" width="340">
</p>

# LANDDY `.lnd` (`lnd-1.2`)

[![Licencia: Apache-2.0](https://img.shields.io/badge/licencia-Apache--2.0-2ed3c6)](LICENSE)

[English](README.md) · **Español** · [简体中文](README.zh-CN.md)

Un **único formato de texto plano UTF-8** que personas e inteligencias artificiales entienden exactamente igual — sin comas frágiles de JSON/YAML, sin archivos auxiliares y sin atarte a ningún proveedor.

- **Inicio rápido interactivo (Para empezar y Técnico, offline, CSP estricta):** [index.html](index.html)
- **Enciclopedia autodocumental completa (todos los bloques, CLI, skills, laboratorio en vivo, casos borde e ideas):** [landdy-onepage.html](landdy-onepage.html)
- **Plan SaaS Lean y Docker Studio (en el workspace padre):** [`../plan-saas-lean/00-MAPA-LEAN.lnd`](../plan-saas-lean/00-MAPA-LEAN.lnd) · [`../landdy-saas/`](../landdy-saas/) · `lnd render` (Apache-2.0)
- **Visor en navegador:** [conocimiento-wiki](https://github.com/vikingux/conocimiento-wiki)

## Ejemplo en 5 segundos

```lnd
// perfil: lnd-1.2 · claves: es · ámbito: hogar

# Casa y Garantías

@nota n-garantia-lavadora
titulo: Garantía lavadora cocina
vence: 2028-06-30
evaporar_en: vista_visitas

Factura guardada en hogar/facturas/lavadora.pdf.
@@
```

## ¿Por qué `.lnd`?

| Capacidad | Word / PDF | JSON / YAML | Markdown libre | LANDDY `.lnd` |
|---|---|---|---|---|
| Editable en cualquier dispositivo (UTF-8) | Lector | Sí | Sí | **Sí** |
| Difícil de romper a mano | Sí | Frágil | Sí | **Sí** |
| Distingue hechos verificados vs. supuestos | No | Manual | No | **Sí (`Verificado` / `Supuesto`)** |
| Oculta partes privadas antes de compartir | No | No | No | **Sí (`evaporar_en:`)** |
| Secretos cifrados invisibles para la IA | No | No | No | **Sí (`@baul` con `age`)** |
| Claves nativas trilingües | Texto | Inglés | Texto | **ES / EN / ZH byte a byte** |

## Qué incluye `lnd-1.2`

- **Gramática EBNF única** ([spec/EBNF.md](spec/EBNF.md)) y **registro tipado declarativo** ([spec/schema-v12.lnd](spec/schema-v12.lnd)) con extensiones aditivas (`ext: paquidermus/v1, ontologia/v1, forense/v1, seguridad/v1, skills/v1`).
- **Especificación completa:** [spec/SPEC.es.md](spec/SPEC.es.md) · [spec/SPEC.md](spec/SPEC.md) · [spec/SPEC.zh-CN.md](spec/SPEC.zh-CN.md) (§1–§21 con RFC-01..14).
- **Seguridad por diseño:** `@baul` cifrado (`age-v1-armor` + `header_hmac_sha256:`), cabecera firmada pre-contenido (`hmac_sha256:` / `ed25519:`), regla `assume` (`actor: Agente` no puede auto-marcar `Verificado`/`decidida`) y exportación HTML con CSP hermética sin JS.
- **100 % retrocompatible** con `lnd-1.1` (y alias heredado `cw-1`).

## Ejemplos destacados

| Escenario | Archivo |
|---|---|
| Casa y hogar (compras, garantías, vacunas, menú semanal) | [examples/es/hogar-rutina-gastos.lnd](examples/es/hogar-rutina-gastos.lnd) |
| Viaje familiar con vista segura (`vista_ninos`) | [examples/es/estudio-y-viaje-familiar.lnd](examples/es/estudio-y-viaje-familiar.lnd) |
| Rotación ciega de claves de infra (`@baul` + saga + MCP) | [examples/es/rotacion-claves-infra.lnd](examples/es/rotacion-claves-infra.lnd) |
| Decisiones ponderadas con condición de reapertura | [examples/es/decisions-1-2.lnd](examples/es/decisions-1-2.lnd) |
| Memoria reutilizable (`@experiencia`) | [examples/es/memory-1-2.lnd](examples/es/memory-1-2.lnd) |

## Verificación (CLI Go 1.27 `lnd` o validador heredado en Python)

```sh
# Recomendado (CLI Go 1.27 de paquidermus-core / paquidermus-index)
lnd validate --strict examples/es/hogar-rutina-gastos.lnd
lnd emit-plan examples/es/rotacion-claves-infra.lnd
lnd project --perfil vista_ninos examples/es/estudio-y-viaje-familiar.lnd

# Scripts de referencia heredados incluidos en el repo (Python 3, sin dependencias)
python3 tools/lnd_check_v12.py --estricto examples/es/hello.lnd
python3 tools/pruebas_v12.py
```

## Licencia y contacto

[Apache-2.0](LICENSE) · Contacto: [info@conocimiento.wiki](mailto:info@conocimiento.wiki)
