<p align="center">
  <img src="assets/paquidermus-logo-800.png" alt="Paquito, el elefante de Paquidermus, dentro de un hexágono, con el texto Paquidermus" width="340">
</p>

# LANDDY `.lnd` (`lnd-1.2`)

[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-2ed3c6)](LICENSE)

**English** · [Español](README.es.md) · [简体中文](README.zh-CN.md)

A **single plain-text UTF-8 format** that both humans and AI agents understand the exact same way — no fragile JSON/YAML commas, no auxiliary metadata files, and zero vendor lock-in.

- **Interactive home (Beginner & Technical, offline, strict CSP):** [index.html](index.html)
- **Complete self-documenting encyclopedia (all blocks, CLI, skills, live browser validator, adoption ideas):** [landdy-onepage.html](landdy-onepage.html)
- **Browser viewer:** [conocimiento-wiki](https://github.com/vikingux/conocimiento-wiki)

## Quick example

```lnd
// profile: lnd-1.2 · keys: en · scope: home

# Home & Warranties

@nota n-washer-warranty
title: Kitchen washer warranty
expires: 2028-06-30
evaporar_en: vista_visitas

Invoice stored in home/invoices/washer.pdf.
@@
```

## Why `.lnd`?

| Capability | Word / PDF | JSON / YAML | Free Markdown | LANDDY `.lnd` |
|---|---|---|---|---|
| Editable anywhere (UTF-8) | Reader | Yes | Yes | **Yes** |
| Hard to break by hand | Yes | Fragile | Yes | **Yes** |
| Fact vs. assumption built-in | No | Manual | No | **Yes (`Verificado` / `Supuesto`)** |
| Role-based pruning before sharing | No | No | No | **Yes (`evaporar_en:`)** |
| Blind encrypted secrets (`age`) | No | No | No | **Yes (`@baul`)** |
| Native trilingual keywords | Text | English | Text | **ES / EN / ZH byte-for-byte** |

## What's in `lnd-1.2`

- **Single EBNF grammar** ([spec/EBNF.md](spec/EBNF.md)) and **declarative typed registry** ([spec/schema-v12.lnd](spec/schema-v12.lnd)) with additive extensions (`ext: paquidermus/v1, ontologia/v1, forense/v1, seguridad/v1, skills/v1`).
- **Full specification:** [spec/SPEC.md](spec/SPEC.md) · [spec/SPEC.es.md](spec/SPEC.es.md) · [spec/SPEC.zh-CN.md](spec/SPEC.zh-CN.md) (§1–§21 including RFC-01..14).
- **Security by design:** encrypted `@baul` (`age-v1-armor` + `header_hmac_sha256:`), pre-content signed header (`hmac_sha256:` / `ed25519:`), fail-closed `assume` rule (`actor: Agente` cannot self-mark `Verificado`/`decidida`), and strict-CSP zero-JS HTML exports.
- **100% backwards compatible** with `lnd-1.1` (and legacy `cw-1` alias).

## Highlighted examples

| Scenario | File |
|---|---|
| Household (warranties, pet vaccines, weekly menu) | [examples/es/hogar-rutina-gastos.lnd](examples/es/hogar-rutina-gastos.lnd) |
| Family trip with safe `vista_ninos` pruning | [examples/es/estudio-y-viaje-familiar.lnd](examples/es/estudio-y-viaje-familiar.lnd) |
| Blind infra key rotation (`@baul` + saga + MCP) | [examples/es/rotacion-claves-infra.lnd](examples/es/rotacion-claves-infra.lnd) |
| Decisions with reopen rules (`en`/`es`/`zh-CN`) | [examples/en/decisions-1-2.lnd](examples/en/decisions-1-2.lnd) |
| Reusable lessons (`@experiencia`) | [examples/en/memory-1-2.lnd](examples/en/memory-1-2.lnd) |

## Verify (Go 1.27 CLI `lnd` or legacy Python checker)

```sh
# Recommended (Go 1.27 CLI from paquidermus-core / paquidermus-index)
lnd validate --strict examples/en/hello.lnd
lnd render prompt
lnd render specstream examples/es/rotacion-claves-infra.lnd
lnd emit-plan examples/es/rotacion-claves-infra.lnd
lnd project --perfil vista_ninos examples/es/estudio-y-viaje-familiar.lnd

# Legacy reference scripts included in this repo (Python 3, no dependencies)
python3 tools/lnd_check_v12.py --estricto examples/en/hello.lnd
python3 tools/pruebas_v12.py
```

## License & Contact

[Apache-2.0](LICENSE) · Contact: [info@conocimiento.wiki](mailto:info@conocimiento.wiki)
