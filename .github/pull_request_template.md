## What and why

<!-- If this changes a rule, a keyword or the grammar: show the .lnd that
     motivates it and say what happens to frozen files. -->

## Checklist

- [ ] `python3 tools/pruebas_v12.py` passes (all tests)
- [ ] `lnd_check_v12.py --estricto examples/*/*.lnd docs/lnd/*/*.lnd` passes
- [ ] If a rule changed: a test that FAILS before this change and passes after
- [ ] If new debt is introduced on purpose: `.lnd-baseline` updated, with a date
- [ ] No new keyword collides with an existing one in any language lexico

## Security

- [ ] This PR does not contain a security fix that must stay private
      (if it does: use the Security tab → Report a vulnerability)
