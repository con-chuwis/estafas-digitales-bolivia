"""Revisa que las tablas estén completas, que no haya direcciones activas y que el diccionario cubra todas las columnas."""
import csv, hashlib, re, sys
from pathlib import Path
D = Path(__file__).resolve().parent.parent / "datos"
dic = {(r["tabla"], r["columna"]) for r in csv.DictReader(open(D / "diccionario.csv", encoding="utf-8"))}
malas = {m.replace("[.]", ".") for r in csv.DictReader(open(D / "dominios.csv", encoding="utf-8")) for m in [r["dominio"]]} | {"lihi1" + ".me", "lihi2" + ".me"} | {r["dominio"].replace("[.]", ".") for r in csv.DictReader(open(D / "centrales.csv", encoding="utf-8"))}
err = []
E = D.parent / "evidencias"
for r in csv.DictReader(open(E / "evidencias.csv", encoding="utf-8")):
    if r["archivo"] and hashlib.sha256((E / r["archivo"]).read_bytes()).hexdigest() != r["sha256_imagen"]: err.append(f"{r['id']}: la imagen no coincide con su huella")
for f in sorted(D.glob("*.csv")) + [E / "evidencias.csv"]:
    t = f.read_text(encoding="utf-8"); filas = list(csv.DictReader(t.splitlines(True)))
    if not filas: err.append(f"{f.name}: vacía")
    if any(None in r or None in r.values() for r in filas): err.append(f"{f.name}: filas con columnas de más o de menos")
    if f.name != "diccionario.csv": err += [f"{f.name}: falta {c} en el diccionario" for c in filas[0] if (f.stem, c) not in dic]
    err += [f"{f.name}: dirección activa {m}" for m in malas if re.search(r"(?<![\w.-])(?:[\w-]+\.)*" + re.escape(m), t)]
    if re.search("Ã[\x80-\xbf©³¡±]", t): err.append(f"{f.name}: texto mal codificado")
print("\n".join(err) or "Todo en orden"); sys.exit(1 if err else 0)
