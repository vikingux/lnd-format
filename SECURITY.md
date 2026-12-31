# Security policy · LANDDY .lnd (format and validator)

## Reporting a vulnerability

**Do not open a public issue for a security problem.** Report it privately:

1. Go to the **Security** tab of this repository → **Report a vulnerability**
   (GitHub private vulnerability reporting is enabled).
2. Or email: **security@vikingux.dev** with a subject starting `[lnd-format]`.

Include: the `.lnd` file or the input that triggers it, the validator version
(`python3 tools/lnd_check_v12.py --version` or the commit), and what you
believe should happen.

Acknowledgement within 5 working days. The fix is prepared privately, and the
advisory (and CVE if applicable) is published **only once a fixed release
exists**. You are credited unless you ask not to be.

## Scope

In scope:

- The validator and parser (`tools/lnd_check_v12.py`, `tools/lnd_parse.py`,
  `tools/lnd_check.py`, `tools/lndfmt.py`): crashes, hangs or memory blow-ups
  on hostile input, and **rule bypasses** — an invalid document that the
  validator reports as clean.
- The reference grammar (`spec/`): an ambiguity that lets two parsers disagree
  about the same file.
- Key and signature handling (`tools/lnd_keys.py`): a signature that verifies
  when it should not, or a key that leaks into output.
- The baseline ratchet (`.lnd-baseline`): a way to hide new debt as old.
- CI workflows: a pull request that gains rights or leaks secrets.

Out of scope:

- The fact that `.lnd` is plain text and readable: that is the design. `@baul`
  encrypts named blocks; the format is not a secret store (see the spec).
- Rendering or styling issues in the demo pages.
- A scanner report without a reproducer.

## Supported versions

| Version | Supported |
|---|---|
| `main` (v1.2-dev) | yes |
| anything older | no |

## Safe harbour

No legal action for good-faith research within scope that does not touch other
people's data, does not degrade the service, and leaves us a reasonable window
before publication.

## What is already in place

- Private vulnerability reporting; advisories published after the fix.
- Secret scanning and push protection; Dependabot alerts and security updates
  for GitHub Actions dependencies.
- `main` protected: pull request + 1 approval + green CI (`validate`), linear
  history, no force-push, no deletion, stale reviews dismissed.
- CI runs with `contents: read`; it cannot write to the repository.
- The validator's default mode is fail-closed: an unknown block or a broken
  `@@` is an error, and the new-debt ratchet (`.lnd-baseline`) never forgives
  a file whose sha256 changed.
