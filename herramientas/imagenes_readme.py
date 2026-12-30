"""Extrae de los cuadernos ejecutados las figuras que muestra el README y las guarda en docs/img/.
Uso (desde la raíz del repositorio): python herramientas/imagenes_readme.py"""
import base64
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FIGURAS = {  # archivo: (cuaderno, inicio del título de la figura)
    "correlacion": ("01", "Figura 5."), "regresion": ("01", "Figura 6."), "variacion_mensual": ("01", "Figura 12."),
    "cantones": ("01", "Figura 13."), "mapa": ("01", "Figura 17."), "calor": ("01", "Figura 20."),
    "promedios_comercio_exterior": ("01", "Figura 25."), "piramide_comercio_exterior": ("01", "Figura 26."),
    "riesgo": ("02", "Figura 8."), "real_esperado": ("03", "Figura 7."), "asociacion": ("05", "Figura 4."),
    "serie": ("08", "Figura 1."), "prueba_modelos": ("08", "Figura 6."), "pronostico": ("08", "Tabla 7 y Figura 7."),
}
destino = RAIZ / "docs" / "img"
destino.mkdir(parents=True, exist_ok=True)
for nombre, (numero, inicio) in FIGURAS.items():
    celdas = json.loads(next((RAIZ / "notebooks").glob(f"{numero}_*.ipynb")).read_text(encoding="utf-8"))["cells"]
    i = next(i for i, c in enumerate(celdas) if "".join(c["source"]).startswith(f"### {inicio}"))
    imagen = next(o["data"]["image/png"] for o in celdas[i + 1]["outputs"] if "image/png" in o.get("data", {}))
    (destino / f"{nombre}.png").write_bytes(base64.b64decode(imagen))
    print(f"docs/img/{nombre}.png")
