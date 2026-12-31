<p align="center">
  <img src="assets/paquidermus-logo-800.png" alt="Paquito, el elefante de Paquidermus, dentro de un hexágono, con el texto Paquidermus" width="340">
</p>

# LANDDY `.lnd` (`lnd-1.2`)

[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-2ed3c6)](LICENSE)
[![CI](https://github.com/vikingux/lnd-format/actions/workflows/lnd-check.yml/badge.svg)](https://github.com/vikingux/lnd-format/actions/workflows/lnd-check.yml)
[![pruebas](https://img.shields.io/badge/pruebas-40%20ok-2ed3c6)](tools/pruebas_v12.py)

**English** · [Español](README.es.md) · [简体中文](README.zh-CN.md)

A **single plain-text UTF-8 format** that both humans and AI agents understand the exact same way — no fragile JSON/YAML commas, no auxiliary metadata files, and zero vendor lock-in.

- **Interactive home (Beginner & Technical, offline, strict CSP):** [index.html](index.html)
- **Complete self-documenting encyclopedia (all blocks, CLI, skills, live browser validator, adoption ideas):** [landdy-onepage.html](landdy-onepage.html)
- **Browser viewer:** [conocimiento-wiki](https://github.com/vikingux/conocimiento-wiki)
- **Security policy:** [SECURITY.md](SECURITY.md) · **Contributing:** [CONTRIBUTING.md](CONTRIBUTING.md)

## If you come for…

| You want to… | Go to |
|---|---|
| see what it looks like | [Quick example](#quick-example) |
| understand the format in one screen | [What's in `lnd-1.2`](#whats-in-lnd-12) |
| read the spec | [spec/SPEC.md](spec/SPEC.md) · [spec/EBNF.md](spec/EBNF.md) · [spec/schema-v12.lnd](spec/schema-v12.lnd) |
| validate a file | [Verify](#verify-go-127-cli-lnd-or-legacy-python-checker) |
| the rules that block a commit (P0) vs warn (P1/P2) | [Severity and the new-debt ratchet](#severity-and-the-new-debt-ratchet) |
| the reference validator's guarantees | [Guarantees](#guarantees) |
| copy a real document | [Highlighted examples](#highlighted-examples) |
| a security problem | [SECURITY.md](SECURITY.md) — do not open a public issue |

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

## Severity and the new-debt ratchet

The validator distinguishes what **blocks** from what **warns**:

| Level | Meaning | Where |
|---|---|---|
| **P0** (`error`) | an unbalanced `@@`, a duplicate id, a broken reference, a broken HMAC/signature, a mutation of a WORM original. **Never forgiven.** | commit gate, ingest gate, publication gate |
| **P1** (`aviso` in a new or touched file) | missing `@fuente` in new documents, a `@claim` verified without a hash (`LND-INT-003`), `lndfmt` not applied to touched blocks | blocks in new files; ratchet in legacy ones |
| **P2** (info/refactor) | language synonyms, NFD/tilde normalisation in search, suggestions | queue |

### The ratchet (`--estricto-nuevo`)

Legacy debt would block every commit if it counted, so it is frozen in `.lnd-baseline`
(path + sha256, generated by `tools/lnd_baseline.py --generar`):

```sh
python3 tools/lnd_check_v12.py --estricto-nuevo archivo.lnd
```

- A file **in the baseline with the same sha256**: its warnings are forgiven (frozen debt).
- A file **not in the baseline**, or **in it but modified** (sha256 changed): it counts in full.
- An **error** is never forgiven, in any file.
- Without a baseline there is no ratchet: everything counts (fail-closed).
- The JSON output keeps `errores` and `avisos` **separate**, so a consumer cannot confuse them:
  `[{"archivo":…,"bloques":…,"errores":0,"avisos":804,"diagnosticos":[…]}]`.

Current frozen debt in `paquidermus-index`: 26 files / 804 warnings (it was 27/806 — fixing the
duplicate ids in the `logistics` pack took 2 out of the count).

## Guarantees

- **Fail-closed.** An unknown block type is an error in strict mode; an unbalanced `@@` is always an
  error; a missing baseline means no forgiveness.
- **Diagnostics never quote secrets.** `LND-SEC-005` prints the **key name** whose value looks
  secret, not the value. Control, zero-width and bidi characters are stripped by the parser
  (`LND-SEC-004`).
- **A validator you can depend on.** 40 tests in `tools/pruebas_v12.py` cover each RFC rule, the
  ratchet (frozen, frozen-but-touched, new-with-debt) and the JSON shape. CI runs them on every PR.
- **Three equivalent lexicons** (`es`/`en`/`zh-CN`): a name written in one language reads in all;
  the Chinese names are gated behind `review: pending-eval` and are not accepted yet.

## Security

Report a vulnerability **privately**: the Security tab → *Report a vulnerability* (or
`security@vikingux.dev`). Never in a public issue. The advisory is published once a fixed release
exists. Scope, timelines and what is already in place: [SECURITY.md](SECURITY.md).

## License & Contact

[Apache-2.0](LICENSE) · Contact: [info@conocimiento.wiki](mailto:info@conocimiento.wiki)
