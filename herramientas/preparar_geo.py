# -*- coding: utf-8 -*-
"""Prepara los límites de provincias y cantones del Ecuador para unirlos con los datos del SRI.

Fuente: geoBoundaries (gbOpen ECU ADM1 y ADM2, versión simplificada).
  - ADM1 (provincias): CC0 1.0, Wikimedia Commons.
  - ADM2 (cantones): INEC / OCHA ROLAC, CC BY 3.0 IGO.

Qué hace:
  1. Agrega a cada provincia la propiedad PROVINCIA con el nombre que usa el SRI (p. ej. "LOS RIOS").
  2. Agrega a cada cantón la provincia a la que pertenece (por posición geográfica) y su nombre SRI.
  3. Redondea las coordenadas a 4 decimales (~11 m) para reducir el tamaño de los archivos.
  4. Guarda aparte los 25 cantones de Guayas (más la zona no delimitada El Piedrero), que son los
     que usan los cuadernos: datos/geo/guayas_cantones.geojson.

Uso (desde la raíz del repositorio):  python herramientas/preparar_geo.py
"""
import io
import json
import re
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib.path import Path as Trazo

RAIZ = Path(__file__).resolve().parents[1]
GEO = RAIZ / "datos" / "geo"
SRI = RAIZ / "datos" / "sri"

# Nombres del SRI que se escriben distinto en el mapa del INEC
EQUIVALENCIAS = {
    "CORONEL MARCELINO MARIDUENA": "CRNEL MARCELINO MARIDUENA",
    "GENERAL ANTONIO ELIZALDE": "GNRAL ANTONIO ELIZALDE",
    "EL EMPALME": "EMPALME",
    "PUEBLO VIEJO": "PUEBLOVIEJO",
    "RIO VERDE": "RIOVERDE",
}


def clave(texto):
    """Mayúsculas, sin tildes ni signos y con espacios simples: sirve para comparar nombres."""
    t = unicodedata.normalize("NFKD", str(texto)).encode("ascii", "ignore").decode().upper()
    t = re.sub(r"[^A-Z0-9 ]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def redondear(coords):
    if isinstance(coords[0], (int, float)):
        return [round(coords[0], 4), round(coords[1], 4)]
    return [redondear(c) for c in coords]


def anillos(geom):
    """Anillos exteriores de un Polygon o MultiPolygon."""
    if geom["type"] == "Polygon":
        return [np.array(geom["coordinates"][0])]
    return [np.array(p[0]) for p in geom["coordinates"]]


def leer_sri(ruta):
    raw = ruta.read_bytes()
    texto = raw[3:].decode("utf-8") if raw.startswith(b"\xef\xbb\xbf") else raw.decode("latin-1")
    sep = max(["|", ",", ";"], key=texto.split("\n", 1)[0].count)
    df = pd.read_csv(io.StringIO(texto), sep=sep, dtype=str, keep_default_na=False)
    df.columns = [c.strip().upper() for c in df.columns]
    return df[["PROVINCIA", "CANTON"]]


# Pares provincia-cantón que existen en los datos del SRI
pares = pd.concat([leer_sri(SRI / f"sri_ventas_{a}.csv") for a in (2023, 2024, 2025)])
pares = pares.map(lambda s: unicodedata.normalize("NFC", s.strip().upper())).drop_duplicates()
nombre_prov = {clave(p): p for p in pares["PROVINCIA"]}
nombre_canton = {(clave(p), EQUIVALENCIAS.get(clave(c), clave(c))): c
                 for p, c in pares[["PROVINCIA", "CANTON"]].itertuples(index=False)}

# 1. Provincias
prov = json.loads((GEO / "ecuador_provincias.geojson").read_text(encoding="utf-8"))
trazos = []
for f in prov["features"]:
    k = clave(f["properties"]["shapeName"])
    f["properties"] = {"PROVINCIA": nombre_prov[k], "NOMBRE": f["properties"]["shapeName"]}
    f["geometry"]["coordinates"] = redondear(f["geometry"]["coordinates"])
    trazos.append((k, [Trazo(a) for a in anillos(f["geometry"])]))

# 2. Cantones: la provincia es la que contiene la mayoría de los vértices del cantón
cant = json.loads((GEO / "ecuador_cantones.geojson").read_text(encoding="utf-8"))
sin_datos = []
for f in cant["features"]:
    vertices = np.vstack(anillos(f["geometry"]))
    votos = {k: sum(int(t.contains_points(vertices).sum()) for t in ts) for k, ts in trazos}
    kp = max(votos, key=votos.get)
    kc = clave(f["properties"]["shapeName"])
    canton_sri = nombre_canton.get((kp, kc))
    if canton_sri is None:
        # Cantón de borde (p. ej. Loreto) o que el SRI registra en otra provincia (La Concordia):
        # si el nombre es único en los datos del SRI, se usa la provincia que indica el SRI
        otros = [(p, c) for (p, k), c in nombre_canton.items() if k == kc]
        if len(otros) == 1:
            kp, canton_sri = clave(otros[0][0]), otros[0][1]
    if canton_sri is None:
        sin_datos.append(f"{f['properties']['shapeName']} ({nombre_prov[kp]})")
    f["properties"] = {"PROVINCIA": nombre_prov[kp], "CANTON": canton_sri or clave(f["properties"]["shapeName"]),
                       "NOMBRE": f["properties"]["shapeName"], "CON_DATOS_SRI": canton_sri is not None}
    f["geometry"]["coordinates"] = redondear(f["geometry"]["coordinates"])

for nombre, g in [("ecuador_provincias.geojson", prov), ("ecuador_cantones.geojson", cant)]:
    (GEO / nombre).write_text(json.dumps(g, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

guayas = {**cant, "features": [f for f in cant["features"] if f["properties"]["PROVINCIA"] == "GUAYAS"]}
(GEO / "guayas_cantones.geojson").write_text(json.dumps(guayas, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

enlazados = {(f["properties"]["PROVINCIA"], f["properties"]["CANTON"]) for f in cant["features"]}
faltan = [f"{p}/{c}" for p, c in pares.itertuples(index=False) if (p, c) not in enlazados and p != "ND"]
print("Provincias:", len(prov["features"]), "| cantones:", len(cant["features"]))
print("Cantones de Guayas:", len(guayas["features"]))
print("Cantones del mapa sin datos en el SRI:", sin_datos)
print("Cantones del SRI sin polígono:", faltan)
