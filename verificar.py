# -*- coding: utf-8 -*-
"""Verifica bitacora.jsonl: cadena de huellas, sellos vs revelados, sello antes del pitazo, CLV y rendimiento. Solo Python 3."""
import hashlib, json, statistics as st, sys

def canon(o): return json.dumps(o, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()

recs = [json.loads(x) for x in open(sys.argv[1] if len(sys.argv) > 1 else "bitacora.jsonl", encoding="utf-8") if x.strip()]
prev, errores, sellos = "0" * 64, 0, {}
for r in recs:
    h = sha(prev + canon({k: v for k, v in r.items() if k != "hash"}))
    if r.get("prev") != prev or r.get("hash") != h:
        print(f"ERROR cadena en la línea #{r.get('n')}"); errores += 1
    prev = r.get("hash")
    if r["tipo"] == "sello":
        sellos[r["n"]] = r
    else:
        s = sellos.get(r["ref"])
        if not s:
            print(f"ERROR #{r['n']}: revela un sello inexistente #{r['ref']}"); errores += 1; continue
        if sha(canon(r["pick"]) + r["sal"]) != s["compromiso"]:
            print(f"ERROR #{r['n']}: la señal revelada NO coincide con la huella sellada #{r['ref']}"); errores += 1
        if s["ts"] >= r["pick"]["ko"]:
            print(f"ERROR #{r['n']}: el sello #{r['ref']} es de DESPUÉS del pitazo"); errores += 1
        if r["pick"]["pista"] != s["pista"]:
            print(f"ERROR #{r['n']}: la pista no coincide con el sello"); errores += 1
rev = [r for r in recs if r["tipo"] == "revelado"]
print(f"{len(recs)} líneas · {len(sellos)} sellos · {len(rev)} revelados · errores: {errores}")
for pista in sorted({r["pick"]["pista"] for r in rev}):
    rs = [r for r in rev if r["pick"]["pista"] == pista]
    c = [r["clv_pct"] for r in rs if r.get("clv_pct") is not None]
    g = [r for r in rs if r.get("resultado") in ("ganada", "perdida")]
    ap = sum(r["pick"]["stake_pct"] for r in g)
    gan = sum(r["pick"]["stake_pct"] * ((r["pick"]["cuota"] - 1) if r["resultado"] == "ganada" else -1) for r in g)
    print(f"  {pista}: {len(rs)} · CLV medio {st.mean(c):+.2f}% · mediana {st.median(c):+.2f}% · rendimiento {gan / ap * 100 if ap else 0:+.1f}%"
          if c else f"  {pista}: {len(rs)} (sin CLV aún)")
print("OK: todo cuadra." if not errores else "HAY ERRORES.")
