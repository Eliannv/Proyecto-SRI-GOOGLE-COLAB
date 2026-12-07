# Proyecto SRI · Google Colab

Análisis de las ventas y compras declaradas al **Servicio de Rentas Internas (SRI)** en el formulario 104 (IVA), con énfasis en la provincia del **Guayas**, 2023–2025, aplicando la metodología **CRISP-DM**.

**Universidad Técnica de Machala** · Inteligencia de Negocios · 7.º semestre "A"
**Docente:** Ing. Bertha Eugenia Mazón Olivo, Mg.
**Integrantes:** Amangandi Maldonado Alex Moises · Carreño Ramón Pedro Jeanpierre · Olmedo Chica Rodrigo Isaac · Valarezo Guamán Kevin Elian

## Cuadernos

| Cuaderno | Contenido | Abrir |
|---|---|---|
| `01_CRISP_DM_SRI_Guayas.ipynb` | Las 6 fases de CRISP-DM: comprensión del negocio, comprensión de los datos, preparación (limpieza, imputación, correlación), modelado (regresiones lineales y series de tiempo), evaluación y despliegue (series de tiempo, barras, mapas) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/01_CRISP_DM_SRI_Guayas.ipynb) |
| `02_Dashboard_SRI.ipynb` | Dashboard interactivo con filtros por provincia, cantón, sector, fechas e indicador; usa los datos que prepara el cuaderno 01 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/02_Dashboard_SRI.ipynb) |

En Colab: *Entorno de ejecución → Ejecutar todo*. No hace falta subir archivos, porque los datos se descargan de este repositorio.

## Estructura

```
datos/
  sri/          CSV originales del SRI 2023, 2024 y 2025 + diccionario de datos
  geo/          límites de provincias y cantones del Ecuador (con los nombres del SRI)
  procesados/   salidas del cuaderno 01 que usa el dashboard
notebooks/      cuadernos 01 y 02
herramientas/   preparar_geo.py (une los límites geográficos con los nombres del SRI)
```

## Fuentes de datos

- **SRI, Ventas y compras (formulario 104)**, Datos Abiertos Ecuador, licencia CC-BY-4.0: <https://datosabiertos.gob.ec/dataset/?organization=sri-servicio-de-rentas-internas>. Los CSV son copias exactas de la edición del 4/10/2026, y el cuaderno lo verifica con su huella SHA-256.
- **geoBoundaries** (Runfola et al., 2020): provincias (CC0 1.0) y cantones (INEC / OCHA ROLAC, CC BY 3.0 IGO).

## Requisitos (si se ejecuta fuera de Colab)

```
pip install -r requirements.txt
```
