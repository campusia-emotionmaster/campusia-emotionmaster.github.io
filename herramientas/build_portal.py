"""Genera index.html del portal CampusIA EMOTION.

Fuentes (en datos/):
  asignaturas.json   una entrada por asignatura (código UMH, nombres es/en/pt, curso, sede, ECTS)
  profesorado.csv    profesorado por asignatura con su ORCID (y la confianza con que se identificó)
  publicadas.json    metadatos de cada app ya publicada: url, repo, doi, version, desc {en,es,pt}, titulo {en,es,pt}

Uso:  python3 herramientas/build_portal.py
"""
import csv
import json
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos"
HERR = RAIZ / "herramientas"

DESARROLLO = {"nombre": "Fernando", "apellidos": "Borrás Rocher",
              "afiliacion": "Universidad Miguel Hernández de Elche", "orcid": "0000-0002-5519-4573"}
COLORES = {"UPO": "#34457F", "UMH": "#6B4FA8", "UNamur": "#2F6E8C"}
AFIL_CORTA = {"Università del Piemonte Orientale": "UPO",
              "Universidad Miguel Hernández de Elche": "UMH",
              "Université de Namur": "UNamur"}


def iniciales(nombre):
    return " ".join(p[0] + "." for p in nombre.replace("-", " ").split())


def autor(p, dev=False):
    a = {"n": f"{p['nombre']} {p['apellidos']}", "cita": f"{p['apellidos']}, {iniciales(p['nombre'])}",
         "af": AFIL_CORTA.get(p["afiliacion"], p["afiliacion"]), "orcid": p.get("orcid") or ""}
    if dev:
        a["dev"] = True
    return a


def catalogo():
    asignaturas = json.loads((DATOS / "asignaturas.json").read_text(encoding="utf-8"))
    prof = list(csv.DictReader((DATOS / "profesorado.csv").open(encoding="utf-8")))
    pub_f = DATOS / "publicadas.json"
    publicadas = json.loads(pub_f.read_text(encoding="utf-8")) if pub_f.exists() else {}
    apps = []
    for s in asignaturas:
        c = str(s["codigo"])
        filas = [r for r in prof if r["codigo"] == c]
        filas.sort(key=lambda r: 0 if r["rol"] == "responsable" else 1)  # responsable primero, luego orden de la guía
        autores, vistos = [autor(DESARROLLO, dev=True)], set()
        for r in filas:
            k = (r["nombre"], r["apellidos"])
            if k not in vistos:
                vistos.add(k)
                autores.append(autor(r))
        p = publicadas.get(c, {})
        apps.append({
            "id": f"umh{c}", "codigo": c, "nombre": f"UMH{c}" + (f" · {s['upo']}" if s.get("upo") else ""),
            "grupo": s["periodo"], "sede": s["sede"], "ects": s["ects"], "color": COLORES[s["sede"]],
            "asig": {k: s[k] for k in ("en", "es", "pt")},
            "url": p.get("url", ""), "repo": p.get("repo", f"https://github.com/campusia-emotionmaster/umh{c}"),
            "doi": p.get("doi", ""), "version": p.get("version", ""), "anio": p.get("anio", 2026),
            "desc": p.get("desc"), "titulo": p.get("titulo", {k: s[k] for k in ("en", "es", "pt")}),
            "autores": autores,
        })
    return apps


def main():
    apps = catalogo()
    html = (HERR / "plantilla.html").read_text(encoding="utf-8")
    html = html.replace("{{CSS}}", (HERR / "base.css").read_text(encoding="utf-8"))
    html = html.replace("{{CLAVE}}", (HERR / "clave.html").read_text(encoding="utf-8"))
    html = html.replace("{{APPS}}", json.dumps(apps, ensure_ascii=False, indent=1))
    assert "{{" not in html, "quedan marcadores sin sustituir"
    (RAIZ / "index.html").write_text(html, encoding="utf-8")
    print(f"index.html: {len(apps)} asignaturas, {sum(1 for a in apps if a['url'])} publicadas, {len(html)//1024} KB")


if __name__ == "__main__":
    main()
