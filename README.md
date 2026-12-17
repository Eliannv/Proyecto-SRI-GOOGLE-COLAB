# Proyecto SRI · Google Colab

**Compras y ventas de las empresas comerciales de la provincia Guayas reportadas en el SRI, 2023–2025: minería de datos con la metodología CRISP-DM**

**Universidad Técnica de Machala** · Inteligencia de Negocios · 7.º semestre "A"
**Docente:** Ing. Bertha Eugenia Mazón Olivo, Mg.
**Integrantes:** Amangandi Maldonado Alex Moises · Carreño Ramón Pedro Jeanpierre · Olmedo Chica Rodrigo Isaac · Valarezo Guamán Kevin Elian

## Alcance

Es el mismo alcance del artículo del primer parcial (data marts con HEFESTO, PostgreSQL, Pentaho y Power BI):

- **Provincia:** Guayas, sus 25 cantones.
- **Sector:** G de la CIIU 4.0, comercio al por mayor y al por menor.
- **Período:** enero 2023 – diciembre 2025.
- **Registros:** 900, uno por cantón y mes.

Los montos están en **UP** (unidad publicada por el SRI), en valores nominales. El cuaderno 01 reproduce los **33 valores** de la Tabla 18 del artículo.

## Tipo de aprendizaje: supervisado

El proyecto usa **aprendizaje supervisado**. Las dos decisiones de la organización destinataria (Cámara de Comercio de Guayaquil) tienen una respuesta que se puede comprobar en los datos:

- **¿Caerán las ventas de un cantón frente al mismo mes del año anterior?** → clasificación.
- **¿Cuánto debería vender un cantón en un mes?** → regresión.

Los modelos se entrenan con 2024 y se evalúan con 2025, un año que no vieron. El aprendizaje no supervisado solo podría agrupar 25 cantones, y esos grupos no se pueden validar contra un resultado conocido.

## Técnica de asociación (cuaderno 05)

Como complemento descriptivo, el cuaderno 05 aplica **reglas de asociación con el algoritmo Apriori**. Cada transacción es un cantón en un mes (575), y sus ítems son 8 condiciones tomadas de los indicadores del artículo (K1, K2, I4, tamaño, trimestre, importaciones y tarifa 0 %). Programa paso a paso las fórmulas de **soporte, confianza, lift, leverage, convicción y mejora** y el propio algoritmo Apriori, y comprueba los resultados con `mlxtend` (Apriori y FP-Growth). Las reglas se buscan con 2024 y se comprueban con 2025.

Resultado principal: cuando las compras de un cantón caen frente al año anterior, sus ventas también caen en el 64,9 % de los casos, 2,8 veces la probabilidad general (lift 2,83).

## Prácticas de la asignatura

| Práctica | Cuaderno | Contenido | Abrir |
|---|---|---|---|
| 7.3-06 | `06_Practica6_Mineria_Descriptiva_SRI.ipynb` | **Aprendizaje no supervisado:** correlación de Pearson, Kendall y Spearman; clustering jerárquico, K-means, K-medoids y DBSCAN; componentes principales y reglas de asociación con los 21 sectores económicos de Guayas | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/06_Practica6_Mineria_Descriptiva_SRI.ipynb) |
| 7.3-07 | `07_Practica7_Mineria_Predictiva_SRI.ipynb` | **Aprendizaje supervisado:** clasificación del riesgo de caída de ventas con 8 modelos en Python y 2 en R, comparación de métricas, modelo empaquetado (.pkl) y ejemplos de predicción | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/07_Practica7_Mineria_Predictiva_SRI.ipynb) |

Son cuadernos independientes: cada uno se abre en Colab y se ejecuta completo con *Entorno de ejecución → Ejecutar todo*.

## Cuadernos (ejecutar en este orden)

| N.º | Cuaderno | Contenido | Abrir |
|---|---|---|---|
| 01 | `01_CRISP_DM_SRI_Guayas.ipynb` | Las 6 fases de CRISP-DM: preguntas P1–P14, comprensión y preparación de los datos (limpieza, imputación, correlación, atípicos), regresión lineal, series de tiempo y pronóstico 2026, y despliegue (series, barras, mapas de los cantones de Guayas) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/01_CRISP_DM_SRI_Guayas.ipynb) |
| 02 | `02_Supervisado_Clasificacion_SRI.ipynb` | **Clasificación:** riesgo de que las ventas de un cantón caigan frente al mismo mes del año anterior (7 algoritmos, SMOTE, GridSearchCV, riesgo para enero de 2026) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/02_Supervisado_Clasificacion_SRI.ipynb) |
| 03 | `03_Supervisado_Regresion_SRI.ipynb` | **Regresión:** ventas esperadas de cada cantón en cada mes (10 algoritmos, incluido SVR, regla de una desviación estándar, GridSearchCV) y alertas de control de 2025 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/03_Supervisado_Regresion_SRI.ipynb) |
| 04 | `04_Dashboard_SRI.ipynb` | **Dashboard interactivo:** filtros por cantón, fechas e indicador; vistas rápidas P1–P14; mapa de Guayas y resultados de los dos modelos | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/04_Dashboard_SRI.ipynb) |
| 05 | `05_Asociacion_SRI.ipynb` | **Técnica de asociación:** reglas de asociación con Apriori, fórmulas de soporte, confianza, lift, leverage, convicción y mejora; comprobación con mlxtend y estabilidad 2024 → 2025 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/05_Asociacion_SRI.ipynb) |

**En Colab:** *Entorno de ejecución → Ejecutar todo*. No hace falta subir archivos: los datos se descargan de este repositorio. Como las salidas de cada cuaderno ya están en `datos/procesados/`, cualquier cuaderno se puede abrir y ejecutar por separado.

## Estructura

```
datos/
  sri/          CSV originales del SRI 2023, 2024 y 2025 y el diccionario de datos
  geo/          límites de los cantones (guayas_cantones.geojson) y archivos del Ecuador de los que se obtiene
  procesados/   salidas de los cuadernos:
                  guayas_g_limpio.csv            900 registros limpios (cuaderno 01)
                  serie_mensual_guayas_g.csv     serie mensual de ventas (01)
                  pronostico_guayas_g_2026.csv   pronóstico 2026, modelos A y B (01)
                  clasificacion_prueba_2025.csv  predicciones de la prueba 2025 (02)
                  riesgo_caida_enero_2026.csv    riesgo de caída por cantón (02)
                  regresion_control_2025.csv     ventas reales y esperadas 2025 (03)
                  reglas_asociacion_guayas_g.csv reglas de asociación seleccionadas (05)
notebooks/      cuadernos 01 a 05 (proyecto) y 06 a 07 (prácticas 6 y 7)
herramientas/   preparar_geo.py (une los límites geográficos con los nombres del SRI)
```

## Fuentes de datos

- **SRI, Ventas y compras (formulario 104)**, Portal de Datos Abiertos Ecuador, licencia CC-BY-4.0: <https://datosabiertos.gob.ec/dataset/?organization=sri-servicio-de-rentas-internas>. Los CSV son copias exactas de la edición descargada el 4/10/2026; el cuaderno 01 lo verifica con su huella SHA-256.
- **geoBoundaries** (Runfola et al., 2020): provincias (CC0 1.0) y cantones del Ecuador (INEC / OCHA ROLAC, CC BY 3.0 IGO). `herramientas/preparar_geo.py` extrae de ellos los 25 cantones de Guayas.

## Requisitos (si se ejecuta fuera de Colab)

```
pip install -r requirements.txt
```
