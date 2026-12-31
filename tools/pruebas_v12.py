"""Pruebas unitarias 1.2: códigos nuevos, «：»/«＠», idioma de claves, término zh renombrado (aliases_legacy) y --migrar."""
import sys, json, pathlib, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import lnd_check_v12 as L
ok = 0
def cods(s, kw=None): return [(x["codigo"], x["nivel"]) for x in L.check(s, kw)[1]]
def t(nombre, cond):
    global ok
    assert cond, nombre; ok += 1; print("ok ·", nombre)
CAB = "# T\n\n// perfil: lnd-1.1 · ámbito: prueba\n\n---\n\n"
t("ES 1.1 sin cambios: decision válida", cods(CAB + "@decision d1\npregunta: ¿A o B?\nopciones: A · B\nelegida: A\nestado: decidida\nfecha: 2026-10-20\n@@\n") == [])
EN = "# T\n\n// profile: lnd-1.1 · scope: prueba\n\n---\n\n@decision d1\nquestion: ¿A o B?\noptions: A · B\nchosen: A\nstatus: decided\ndate: 2026-10-20\n@@\n"
t("EN equivalente sin diagnósticos", cods(EN) == [])
ZH = "# T\n\n// 规范版本：lnd-1.1 · 范围：prueba\n\n---\n\n＠决策 d1\n问题：¿A o B?\n选项：A · B\n选定：A\n状态：已定\n日期：2026-10-20\n＠＠\n"
t("zh revisado: los términos viejos (规范, 已决) siguen válidos con solo info KEY-003", set(cods(ZH.replace("规范版本：", "规范：").replace("已定", "已决"))) == {("LND-KEY-003", "info")})
t("ZH con «：» y «＠» sin diagnósticos", cods(ZH) == [])
t("mismo árbol es/en/zh", L.arbol(L.convertir(EN, "es")) == L.arbol(EN) == L.arbol(ZH))
t("zh conserva «：»/«＠» al formatear en zh", L.convertir(ZH, "zh") == ZH and "：" not in L.convertir(ZH, "en"))
MIX = "# T\n\n// profile: lnd-1.1\n\n---\n\n@decision d1\nquestion: A?\nopciones: A · B\n@@\n"
t("KEY-001 aviso al mezclar claves", ("LND-KEY-001", "aviso") in cods(MIX))
m = [x for x in L.check(MIX)[1] if x["codigo"] == "LND-KEY-001"]
t("KEY-001 sugiere la clave del idioma del archivo (options)", m and "«options»" in m[0]["mensaje"] and "«options»" in L.traducir(m[0], "en"))
m = [x for x in L.check(EN.replace("question: ¿A o B?\n", ""))[1] if x["codigo"] == "LND-DEC-001"]
t("mensaje cita la clave en el idioma del archivo (question)", m and "«question»" in m[0]["mensaje"] and "«question»" in L.traducir(m[0], "en"))
t("mensaje en zh con clave zh", any("「选项」" in L.traducir(x, "zh") for x in L.check(L.convertir("# T\n\n---\n\n@decision d1\nquestion: A?\n@@\n", "zh"))[1] if x["codigo"] == "LND-DEC-002"))
t("KEY-002 sugiere ante errata", any(x["codigo"] == "LND-KEY-002" and "«question»" in x["mensaje"] for x in L.check("# T\n\n// profile: lnd-1.1\n\n---\n\n@decision d\nquestoin: A?\noptions: A · B\n@@\n")[1]))
t("KEY-002b ante claves: xx", ("LND-KEY-002", "aviso") in cods(CAB.replace("ámbito: prueba", "claves: fr")))
CIC = CAB + "@nota a\nreemplaza: @(b)\n@@\n\n@nota b\nreemplaza: @(a)\n@@\n"
t("REF-010 ciclo en reemplaza", ("LND-REF-010", "error") in cods(CIC))
t("REF-006 reemplaza sin destino", ("LND-REF-006", "aviso") in cods(CAB + "@nota a\nreemplaza: @(zzz)\n@@\n"))
EXP = CAB + "@experiencia x1\naplica_a: dns\nusos: tres\n@@\n"
t("EXP-001 (leccion, origen) y EXP-002 (usos)", [c for c, _ in cods(EXP)].count("LND-EXP-001") == 2 and ("LND-EXP-002", "aviso") in cods(EXP))
t("@moved sin moved_to → REF-009 en en", ("LND-REF-009", "error") in cods("# T\n\n---\n\n@moved m\ndate: 2026-10-20\n@@\n"))
# término zh renombrado: copia temporal de keywords.json con 选项 → 选择项 y 选项 en aliases_legacy
kw = json.loads(pathlib.Path(L.__file__).with_name("keywords.json").read_text("utf-8"))
kw["campos"]["options"]["zh"] = "选择项"; kw["campos"]["options"]["aliases_legacy"]["zh"] = ["选项"]
with tempfile.TemporaryDirectory() as d:
    p = pathlib.Path(d) / "keywords.json"; p.write_text(json.dumps(kw, ensure_ascii=False), "utf-8"); K2 = L.Palabras(p)
    c2 = cods(ZH, K2)
    t("zh viejo sigue válido: solo info KEY-003", c2 == [("LND-KEY-003", "info")])
    mig = L.convertir(ZH, None, K2, migrar=True)
    t("--migrar reescribe 选项 → 选择项 y nada más", "选择项：A · B" in mig and mig.replace("选择项", "选项") == ZH and cods(mig, K2) == [])
DV = CAB + "@decision d\npregunta: ¿A?\nopciones: A · B · C\n"
t("confianza fuera de 0–1 → DEC-008", ("LND-DEC-008", "aviso") in cods(DV + "confianza: 1,4\n@@\n") and cods(DV + "confianza: 0,7\n@@\n") == [])
t("candidatas fuera de opciones → DEC-007", ("LND-DEC-007", "aviso") in cods(DV + "candidatas: A · D\n@@\n") and cods(DV + "candidatas: A · B\n@@\n") == [])
t("abstenida con elegida y sin reabrir_si → 2 avisos DEC-005", [c for c, _ in cods(DV + "estado: abstenida\nelegida: A\n@@\n")].count("LND-DEC-005") == 2)
t("abstenida bien formada sin diagnósticos, igual en zh", cods(DV + "estado: abstenida\nreabrir_si: hay datos\n@@\n") == [] == cods(L.convertir(DV + "estado: abstenida\nreabrir_si: hay datos\n@@\n", "zh")))
IFR = CAB + "@iframe v\nsrc: {}\n@@\n"
AT = "@"  # «@» aparte para que el gate de fugas no lo lea como correo
MALAS = ("https://evil.com\\" + AT + "www.youtube.com/x", "https://evil.com" + AT + "www.youtube.com/x", "https://www.youtube.com" + AT + "evil.com/x", "https://www.youtube.com\\.evil.com/x", "https://www.youtube.com\t.evil.com/x")
t("SEC-001: «\\», «usuario@» o controles en src de @iframe → error (el navegador abriría otro host)", all(("LND-SEC-001", "error") in cods(IFR.format(u)) for u in MALAS) and ("LND-SEC-001", "error") not in cods(IFR.format("https://www.youtube.com/embed/x?a=1#t")))
# ---- RFC-04 · validador duro ----
t("RFC-04: @@ faltante (LND-SYN-004) es aviso", ("LND-SYN-004", "aviso") in cods(CAB + "@nota n1\ntitulo: Sin cierre\n"))
t("RFC-04: línea truncada con '>' en tabla o ** → LND-SYN-006", ("LND-SYN-006", "aviso") in cods(CAB + "@table t1\n| a | b>\n@@\n") and ("LND-SYN-006", "aviso") in cods(CAB + "@nota n1\ntexto: **sin cerrar>\n@@\n"))
t("RFC-04: cita '>' y URL <https://...> no son truncamiento", ("LND-SYN-006", "aviso") not in cods(CAB + "@nota n1\n\n> cita\nVer <https://example.com>\n@@\n"))
t("RFC-04: fuente_ref: y enmienda_sobre: huérfanas → REF-011/REF-012", ("LND-REF-011", "aviso") in cods(CAB + "@nota n1\nfuente_ref: f-no\n@@\n") and ("LND-REF-012", "aviso") in cods(CAB + "@nota n1\nenmienda_sobre: n-no\n@@\n"))
t("RFC-04: mcp_token: en claro → error LND-SEC-005; sha256 → solo info LND-DEP-001", ("LND-SEC-005", "error") in cods(CAB + "@config c\nmcp_token: secreto_en_claro\n@@\n") and ("LND-DEP-001", "info") in cods(CAB + "@config c\nmcp_token: sha256:" + "a" * 64 + "\n@@\n"))
t("RFC-04: id duplicado → error LND-ESQ-001 sin excepción", ("LND-ESQ-001", "error") in cods(CAB + "@nota dup\ntitulo: 1\n@@\n\n@nota dup\ntitulo: 2\n@@\n"))
_doc, _diags = L.check(CAB + "@nota n1\ntitulo: Sin cierre\n")
t("RFC-04: diagnósticos JSON traen linea, columna, id, codigo", all(k in _diags[0] for k in ("linea", "columna", "id", "codigo")) and _diags[0]["id"] == "n1")
# ---- RFC-01 · @baul cifrado ----
_armor = "-----BEGIN AGE ENCRYPTED FILE-----\nYWdlLWVuY3J5cHRpb24ub3JnL3YxCg==\n-----END AGE ENCRYPTED FILE-----"
_bdoc_bad = CAB + "@baul b1\nhandle_id: http://mal\ndesbloqueo: env_var\npolitica_aad: host=x\nheader_hmac_sha256: " + "0" * 64 + "\n\ntexto-en-claro\n@@\n"
_bcods = {c for c, _ in cods(_bdoc_bad)}
t("RFC-01: @baul inválido reporta BAUL-001, 002, 005", {"LND-BAUL-001", "LND-BAUL-002", "LND-BAUL-005"} <= _bcods)
_bdoc_ok = CAB + "@baul b1\nhandle_id: vault://api/key\nformato: age-v1-armor\ndestinatarios: age1abc\ndesbloqueo: cli_tty\npolitica_aad: host=a;ttl=300\nheader_hmac_sha256: "
import hashlib as _hl, hmac as _hm
_tmp_b = L.parse(_bdoc_ok + "0" * 64 + "\n\n" + _armor + "\n@@\n")[0]["items"][0]
_mac = _hm.new(b"k1", L._baul_canonical(_tmp_b).encode("utf-8"), _hl.sha256).hexdigest()
_bdoc_signed = _bdoc_ok + _mac + "\n\n" + _armor + "\n@@\n"
t("RFC-01: @baul válido pasa con clave HMAC", L.check(_bdoc_signed, hmac_key=b"k1")[1] == [])
t("RFC-01: alterar 1 carácter en politica_aad falla con LND-BAUL-004", any(d["codigo"] == "LND-BAUL-004" for d in L.check(_bdoc_signed.replace("ttl=300", "ttl=301"), hmac_key=b"k1")[1]))
# ---- RFC-03 · cabecera firmada pre-contenido ----
_hbody = "# Titulo\n\n// perfil: lnd-1.2\n\n---\n\n@nota n1\ntitulo: Ok\n@@\n"
_hpref = "// lnd_case: c1 · commit: abc1234"
_hsig = _hm.new(b"hk", (_hpref + "\n" + _hbody).encode("utf-8"), _hl.sha256).hexdigest()
_hdoc = f"{_hpref} · hmac_sha256: {_hsig}\n{_hbody}"
t("RFC-03: cabecera firmada válida pasa con clave HMAC", L.check(_hdoc, hmac_key=b"hk")[1] == [])
t("RFC-03: alterar 1 carácter en cabecera firmada falla con LND-HDR-002", any(d["codigo"] == "LND-HDR-002" for d in L.check(_hdoc.replace("c1", "c2"), hmac_key=b"hk")[1]))
t("RFC-03: cabecera firmada después de '#' falla con LND-HDR-001", any(d["codigo"] == "LND-HDR-001" for d in L.check("# T\n" + _hdoc, hmac_key=b"hk")[1]))
# ---- trinquete del baseline (--estricto-nuevo) ----
import json as _js, pathlib as _pl, subprocess as _sp, sys as _sys, tempfile as _tf
_val = str(_pl.Path(L.__file__).parent / "lnd_check_v12.py")
_legacy = CAB + "@nota n1\ntitulo: Deuda heredada\nseccion: 1\n@@\n"   # «seccion» es clave sin registrar


def _baseline_run(raiz, archivo):
    r = _sp.run([_sys.executable, _val, "--estricto-nuevo", "--json", str(archivo)],
                capture_output=True, text=True)
    datos = _js.loads(r.stdout)
    return sum(x["errores"] for x in datos)


with _tf.TemporaryDirectory() as _td:
    raiz = _pl.Path(_td)
    congelado = raiz / "viejo.lnd"
    congelado.write_text(_legacy, encoding="utf-8")
    t("RFC-04: sin baseline, --estricto-nuevo cuenta los avisos", _baseline_run(raiz, congelado) == 1)
    import hashlib as _h2
    base = {"version": 1, "corte": "2026-12-31", "archivos": {
        "viejo.lnd": {"sha256": _h2.sha256(congelado.read_bytes()).hexdigest(), "estricto": 1}}}
    (raiz / ".lnd-baseline").write_text(_js.dumps(base), encoding="utf-8")
    t("RFC-04: congelado en el baseline, --estricto-nuevo perdona la deuda", _baseline_run(raiz, congelado) == 0)
    congelado.write_text(_legacy + "\n", encoding="utf-8")
    t("RFC-04: congelado pero tocado (sha cambia) vuelve a contar la deuda", _baseline_run(raiz, congelado) == 1)
    nuevo = raiz / "nuevo.lnd"
    nuevo.write_text(_legacy, encoding="utf-8")
    t("RFC-04: archivo nuevo con la misma deuda no se perdona", _baseline_run(raiz, nuevo) == 1)
print(f"{ok} pruebas ok")
