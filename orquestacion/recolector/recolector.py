#!/usr/bin/env python3
"""Recolector de Visión Agencia: arma las 3 cubetas y la carpeta mínima por cliente.

Lee:
  data/clientes/*.json, data/cartera.json        (si existen en el repo)
  orquestacion/entradas/conversaciones.csv
  orquestacion/entradas/glimmer.csv
  orquestacion/entradas/audios/<slug>/

Escribe:
  orquestacion/CUBETAS.md
  orquestacion/cubetas.json
  orquestacion/clientes/<slug>/...

Nunca pisa impulso_aprobado.md ni diagrama_atencion.json si ya existen.
Sin GPU, sin red, sin API. Uso:
  python3 orquestacion/recolector/recolector.py [--dias 7] [--todas]
"""
from __future__ import annotations

import argparse
import csv
import json
import shutil
import subprocess
from datetime import date, datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
ORQ = RAIZ / "orquestacion"
ENTRADAS = ORQ / "entradas"
PLANTILLAS = ORQ / "plantillas"
CLIENTES = ORQ / "clientes"
AUDIO_EXT = {".opus", ".ogg", ".mp3", ".m4a", ".wav", ".aac"}

CUBETAS = {
    "1_estrategia": "Cubeta 1 · Estrategia (hablaron, sin anuncio)",
    "2_impulso_a_8": "Cubeta 2 · Impulso a 8 (calificados < 8)",
    "3a_muestra_con_material": "Cubeta 3 · Muestra gratis — ya mandaron material",
    "3b_muestra_recordatorio": "Cubeta 3 · Muestra gratis — solo recordatorio",
}


def si(v: str | None) -> bool:
    return (v or "").strip().lower() in {"si", "sí", "s", "yes", "y", "1", "true", "x"}


def leer_csv(nombre: str) -> list[dict]:
    p = ENTRADAS / nombre
    if not p.exists():
        return []
    with p.open(newline="", encoding="utf-8") as f:
        return [{k.strip(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)
                if any((v or "").strip() for v in r.values())]


def fecha(s: str) -> date | None:
    try:
        return datetime.strptime(s[:10], "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return None


def nota(s: str) -> float | None:
    try:
        return float(s.replace(",", "."))
    except (ValueError, AttributeError):
        return None


def cargar_repo() -> dict[str, dict]:
    datos: dict[str, dict] = {}
    carpeta = RAIZ / "data" / "clientes"
    if carpeta.is_dir():
        for p in sorted(carpeta.glob("*.json")):
            try:
                datos[p.stem] = {"estado_json": json.loads(p.read_text(encoding="utf-8"))}
            except json.JSONDecodeError:
                datos[p.stem] = {"estado_json": {}}
    cartera = RAIZ / "data" / "cartera.json"
    if cartera.exists():
        for c in json.loads(cartera.read_text(encoding="utf-8")).get("clientes", []):
            datos.setdefault(c["slug"], {})["cartera"] = c
    return datos


def duracion(p: Path) -> float | None:
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
            capture_output=True, text=True, timeout=20,
        ).stdout.strip()
        return round(float(out), 1)
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return None


def audios_de(slug: str) -> list[dict]:
    d = ENTRADAS / "audios" / slug
    if not d.is_dir():
        return []
    res = []
    for p in sorted(d.iterdir()):
        if p.suffix.lower() in AUDIO_EXT:
            txt = p.with_suffix(".txt")
            res.append({
                "archivo": p.name,
                "segundos": duracion(p),
                "transcripcion": txt.read_text(encoding="utf-8").strip() if txt.exists() else None,
            })
    return res


def clasificar(conv: list[dict], glim: list[dict], dias: int) -> dict[str, dict]:
    hoy = date.today()
    por_slug: dict[str, dict] = {}

    bajos: dict[str, list[dict]] = {}
    for g in glim:
        n = nota(g.get("nota", ""))
        if g.get("slug") and n is not None and n < 8:
            bajos.setdefault(g["slug"], []).append({**g, "nota": n})

    for c in conv:
        slug = c.get("slug")
        if not slug:
            continue
        tipo = c.get("tipo", "").lower()
        f = fecha(c.get("ultimo_mensaje", ""))
        reciente = f is not None and (hoy - f).days <= dias

        if tipo == "prospecto" and si(c.get("muestra_ofrecida")):
            cub = "3a_muestra_con_material" if si(c.get("mando_material")) else "3b_muestra_recordatorio"
        elif slug in bajos:
            cub = "2_impulso_a_8"
        elif reciente and not si(c.get("anuncio_en_proceso")):
            cub = "1_estrategia"
        else:
            continue
        por_slug[slug] = {"cubeta": cub, "conversacion": c, "glimmer": bajos.get(slug, [])}

    for slug, piezas in bajos.items():
        por_slug.setdefault(slug, {"cubeta": "2_impulso_a_8", "conversacion": {}, "glimmer": piezas})
    return por_slug


def ficha(slug: str, info: dict, repo: dict) -> dict:
    r = repo.get(slug, {})
    est, cart, conv = r.get("estado_json", {}), r.get("cartera", {}), info.get("conversacion", {})
    peor = min(info.get("glimmer") or [{}], key=lambda g: g.get("nota", 99))
    return {
        "dueno": slug,
        "nombre": conv.get("nombre") or cart.get("nombre") or est.get("cliente") or slug,
        "cubeta": info["cubeta"],
        "tipo": conv.get("tipo") or ("cliente" if slug in repo else "prospecto"),
        "giro": conv.get("giro") or cart.get("giro"),
        "oferta": conv.get("oferta") or est.get("oferta"),
        "zona": conv.get("zona"),
        "restricciones": conv.get("restricciones"),
        "material_disponible": conv.get("material"),
        "ultimo_pedido": conv.get("pidio"),
        "ultimo_mensaje": conv.get("ultimo_mensaje"),
        "glimmer": {
            "peor_nota": peor.get("nota"),
            "pieza": peor.get("pieza"),
            "defecto_que_frena_el_8": peor.get("defecto"),
            "falta_material": peor.get("falta_material"),
            "todas": info.get("glimmer", []),
        },
        "repo": {
            "fase": est.get("fase_actual") or cart.get("fase"),
            "video": (est.get("video") or {}).get("estado") or cart.get("videoEstado"),
            "voz_clonada": cart.get("vozClonada", (est.get("voz") or {}).get("clonada")),
            "nota_carlos": cart.get("nota"),
            "faltan": cart.get("faltan"),
        },
        "referencia_instagram": None,
        "generado": datetime.now().isoformat(timespec="seconds"),
    }


def estilo(slug: str, audios: list[dict]) -> dict:
    base = json.loads((PLANTILLAS / "estilo_carlos.json").read_text(encoding="utf-8"))
    base["dueno"] = slug
    txt = ENTRADAS / "audios" / slug / "estilo.txt"
    if txt.exists():
        base["como_le_habla"] = [l.strip("-• ").strip() for l in txt.read_text(encoding="utf-8").splitlines() if l.strip()]
    base["audios_referencia"] = audios
    return base


def escribir_carpeta(slug: str, info: dict, repo: dict) -> None:
    d = CLIENTES / slug
    (d / "audios_referencia").mkdir(parents=True, exist_ok=True)
    (d / "ficha_contexto.json").write_text(
        json.dumps(ficha(slug, info, repo), ensure_ascii=False, indent=2), encoding="utf-8")

    auds = audios_de(slug)
    for a in auds:
        origen = ENTRADAS / "audios" / slug / a["archivo"]
        shutil.copy2(origen, d / "audios_referencia" / a["archivo"])
    (d / "estilo_carlos.json").write_text(
        json.dumps(estilo(slug, auds), ensure_ascii=False, indent=2), encoding="utf-8")

    for nombre in ("impulso_aprobado.md", "diagrama_atencion.json"):
        destino = d / nombre
        if not destino.exists():
            destino.write_text(
                (PLANTILLAS / nombre).read_text(encoding="utf-8").replace("{{slug}}", slug),
                encoding="utf-8",
            )
    if not (d / "LOG.md").exists():
        (d / "LOG.md").write_text(f"# LOG · {slug}\n", encoding="utf-8")


def tabla(por_slug: dict[str, dict], repo: dict, conv_vacio: bool, glim_vacio: bool) -> str:
    l = [f"# Cubetas · {datetime.now():%Y-%m-%d %H:%M}", ""]
    if conv_vacio or glim_vacio:
        faltan = [n for n, v in (("conversaciones.csv", conv_vacio), ("glimmer.csv", glim_vacio)) if v]
        l += [f"> Faltan datos frescos en `entradas/`: {', '.join(faltan)}. "
              "Esos CSV no se commitean.", ""]
    total = len(por_slug)
    l += [f"**Agentes a abrir: {total}** (1 por cliente)", "", "| Cubeta | Agentes |", "|---|---|"]
    for k, t in CUBETAS.items():
        l.append(f"| {t} | {sum(1 for v in por_slug.values() if v['cubeta'] == k)} |")
    for k, t in CUBETAS.items():
        filas = [(s, v) for s, v in por_slug.items() if v["cubeta"] == k]
        if not filas:
            continue
        l += ["", f"## {t}", "", "| Cliente | Dato clave | Material | Audios |", "|---|---|---|---|"]
        for s, v in sorted(filas):
            c, f = v["conversacion"], ficha(s, v, repo)
            if k == "2_impulso_a_8":
                clave = f"{f['glimmer']['peor_nota']} · {f['glimmer']['defecto_que_frena_el_8'] or '¿defecto?'}"
                mat = f["glimmer"]["falta_material"] or "—"
            else:
                clave = c.get("pidio") or f.get("giro") or "—"
                mat = c.get("material") or "—"
            n_aud = len(audios_de(s))
            l.append(f"| `{s}` {f['nombre']} | {clave} | {mat} | {n_aud if n_aud else '0'} |")
    l += ["", "Esas carpetas no se suben a git. Al cerrar: `bash scripts/limpiar.sh`."]
    return "\n".join(l) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dias", type=int, default=7, help="ventana de 'hablaron estos días' para la cubeta 1")
    ap.add_argument("--todas", action="store_true", help="crea carpeta también a los clientes del repo sin cubeta")
    a = ap.parse_args()

    repo = cargar_repo()
    conv, glim = leer_csv("conversaciones.csv"), leer_csv("glimmer.csv")
    por_slug = clasificar(conv, glim, a.dias)

    for slug, info in por_slug.items():
        escribir_carpeta(slug, info, repo)
    if a.todas:
        for slug in repo:
            if slug not in por_slug:
                escribir_carpeta(slug, {"cubeta": "sin_cubeta", "conversacion": {}, "glimmer": []}, repo)

    (ORQ / "cubetas.json").write_text(json.dumps(
        {s: {"cubeta": v["cubeta"]} for s, v in sorted(por_slug.items())}, ensure_ascii=False, indent=2), encoding="utf-8")
    (ORQ / "CUBETAS.md").write_text(tabla(por_slug, repo, not conv, not glim), encoding="utf-8")
    print((ORQ / "CUBETAS.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
