"""Recalcula las cifras del especial a partir de datos/ y las compara con las publicadas. Solo biblioteca estándar."""
import csv, statistics as st, sys
from pathlib import Path
D = Path(__file__).resolve().parent.parent / "datos"
lee = lambda n: list(csv.DictReader(open(D / f"{n}.csv", encoding="utf-8")))

casos = lee("casos_ola"); montos = sorted(float(r["monto_bs"]) for r in casos if r["monto_bs"].strip())
an, man, dom = lee("anuncios"), lee("anuncios_manana"), lee("dominios")
pag = list({r["id_pagina"]: r for r in an}.values()); con_fecha = [r["pagina_creada"] for r in pag if r["pagina_creada"].endswith("UTC")]
ratito = [r for r in dom if r["familia"] == "Ratito"]
ordenes = lee("xuper_ordenes"); rp = lee("ratito_permisos")
C = {
 "relatos publicados": (len(casos), 28), "relatos con monto": (len(montos), 21),
 "suma en bolivianos": (sum(montos), 1209796), "mediana en bolivianos": (st.median(montos), 56169),
 "monto menor": (montos[0], 1000), "monto mayor": (montos[-1], 189000),
 "anuncios a las 12:28": (len(an), 72), "páginas que los publicaban": (len(pag), 10),
 "páginas con fecha de creación": (len(con_fecha), 8), "creadas el 15 o 16 de diciembre": (sum(f >= "2026-12-15" for f in con_fecha), 7),
 "páginas sin seguidores": (sum(r["seguidores_pagina"] == "0" for r in pag), 9),
 "anuncios contados en la mañana": (sum(int(r["anuncios_activos"]) for r in man), 153),
 "direcciones de la familia de Ratito": (len(ratito), 57), "que respondían el 16 de diciembre": (sum(r["estado_hoy"].startswith("responde 200") for r in ratito), 42),
 "registradas el 12 de diciembre": (sum(r["registro"] == "2026-12-12" for r in dom), 15),
 "Ratito, permisos": (len(rp), 50), "Ratito, funciones a distancia": (len(lee("ratito_funciones")), 66),
 "Ratito, páginas con la misma pareja de servidores que la central": (sum(r["servidores_de_nombres"] == "emma/randall" for r in ratito), 23),
 "Xuper TV, permisos": (len(lee("xuper_permisos")), 59), "Xuper TV, órdenes": (len(ordenes), 56),
 "Xuper TV, órdenes que ya tenía PlayPraetor": (sum(r["esta_en_playpraetor_2025"].startswith("si") for r in ordenes), 51),
}
mal = 0
for k, (v, p) in C.items():
    ok = abs(v - p) < 0.5; mal += not ok; print(f"{'ok ' if ok else 'MAL'} {k}: {v:g}" + ("" if ok else f" (publicado: {p})"))
sys.exit(1 if mal else 0)
