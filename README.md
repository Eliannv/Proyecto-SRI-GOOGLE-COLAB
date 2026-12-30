<div align="center">

# Compras y ventas de las empresas comerciales de Guayas reportadas en el SRI, 2023–2025

**Minería de datos con la metodología CRISP-DM en Google Colab**

Universidad Técnica de Machala · Tecnologías de la Información · Inteligencia de Negocios · 7.º semestre "A"

![Dashboard del sector comercial de Guayas](docs/img/proyecto_resumen.png)

**[Abrir el dashboard en Colab](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/00_PROYECTO_FINAL_SRI_Guayas.ipynb) · [Artículo en PDF](docs/Articulo_Mineria_Datos_SRI_Guayas.pdf) · [Artículo en Word](docs/Articulo_Mineria_Datos_SRI_Guayas.docx)**

</div>

**Docente:** Ing. Bertha Eugenia Mazón Olivo, Mg.<br>
**Integrantes:** Amangandi Maldonado Alex Moises · Carreño Ramón Pedro Jeanpierre · Olmedo Chica Rodrigo Isaac · Valarezo Guamán Kevin Elian

## Qué hace el proyecto

La **Cámara de Comercio de Guayaquil** necesita decidir qué períodos comparar en sus reportes y qué cantones examinar con detalle. Este proyecto le responde con datos abiertos del SRI: describe qué pasó con las ventas y compras, **pronostica 2026** y señala **qué cantones tienen riesgo de vender menos**.

| | |
|---|---|
| **Ámbito** | Provincia del Guayas, 25 cantones |
| **Sector** | G de la CIIU 4.0: comercio al por mayor y al por menor |
| **Período** | Enero de 2023 a diciembre de 2025 (36 meses) |
| **Registros** | 900: uno por cantón y mes |
| **Unidad** | UP, unidad publicada por el SRI, en valores nominales |

### Resultados principales

- Las ventas crecieron **4,97 % en 2024 y 10,31 % en 2025**. Diciembre y junio son siempre los meses más altos.
- Para 2026 se pronostican **44.644 millones de UP, un 9,0 % más** que en 2025.
- **Guayaquil concentra el 79 %** de las ventas; con Samborondón y Durán suman el 92 %.
- Guayaquil importa más de lo que exporta. **Durán, Samborondón y Yaguachi** hacen lo contrario.
- **Simón Bolívar** es el cantón con más riesgo de vender menos en enero de 2026.

## Cuadernos del proyecto

Se abren en Google Colab con un clic. Luego, *Entorno de ejecución → Ejecutar todo*. No hay que subir archivos: los datos se descargan de este repositorio.

| N.º | Cuaderno | Contenido | Abrir |
|---|---|---|---|
| **00** | **Proyecto final** | Lo más importante de todo: data marts, KPI, análisis, pronóstico, riesgo y **dashboard interactivo** | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/00_PROYECTO_FINAL_SRI_Guayas.ipynb) |
| 01 | CRISP-DM | Negocio, datos, limpieza, correlación, regresión lineal, mapas, barras, pirámides y respuestas a las preguntas | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/01_CRISP_DM_SRI_Guayas.ipynb) |
| 02 | Clasificación | Riesgo de que las ventas de un cantón caigan (Random Forest y otros 6 algoritmos) | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/02_Supervisado_Clasificacion_SRI.ipynb) |
| 03 | Regresión | Ventas esperadas de cada cantón y alertas de control (10 algoritmos) | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/03_Supervisado_Regresion_SRI.ipynb) |
| 08 | **Series de tiempo con filtros** | Pronóstico de ventas, compras, exportaciones o importaciones para cualquier cantón: ARIMA, SARIMA, Holt-Winters y Random Forest | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/08_Series_de_Tiempo_SRI.ipynb) |
| 04 | Dashboard, versión anterior | Primera versión, reemplazada por el dashboard del cuaderno 00 | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/04_Dashboard_SRI.ipynb) |
| 05 | Asociación | Reglas de asociación con Apriori: soporte, confianza y lift | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/05_Asociacion_SRI.ipynb) |

Los cuadernos 06 y 07 son [prácticas de la asignatura](#prácticas-de-la-asignatura) con los mismos datos.

Cada gráfico plantea antes la **pregunta que responde** y después el **resultado obtenido**.

### Dashboard del proyecto final

Siete páginas (resumen, evolución, cantones, comercio exterior, pronóstico, riesgo y alertas, y data marts) con filtros de cantón, variable, período y modelo. Los KPI se calculan con SQL sobre dos data marts en SQLite.

![Página de pronóstico del dashboard](docs/img/proyecto_pronostico.png)

![Página de cantones](docs/img/proyecto_cantones.png)

![Página de comercio exterior](docs/img/proyecto_comercio_exterior.png)

## Metodología: CRISP-DM

```mermaid
flowchart LR
    A["1 · Negocio<br/>15 preguntas"] --> B["2 · Datos<br/>3 archivos del SRI"]
    B --> C["3 · Preparación<br/>900 registros limpios"]
    C --> D["4 · Modelado<br/>regresión, series de tiempo,<br/>clasificación, asociación"]
    D --> E["5 · Evaluación<br/>prueba con 2025"]
    E --> F["6 · Despliegue<br/>dashboard y pronósticos"]
    E -. ajustes .-> C
```

Los modelos aprenden con 2023–2024 y se prueban con **2025, un año que no vieron**.

## Variables de entrada y de salida

La **salida** es lo que el modelo predice. Las **entradas** son los datos que usa para lograrlo.

| Modelo | Salida | Entradas | Error o acierto en 2025 |
|---|---|---|---|
| Series de tiempo (SARIMA) | **una** variable: ventas, compras, exportaciones o importaciones | valores pasados de la misma variable, por año y mes | error medio (MAPE) de 5,62 % en ventas de Guayas |
| Clasificación (Random Forest) | ¿caen las ventas? sí o no | variaciones recientes, compras/ventas, tamaño del cantón y mes | la lista de los 5 cantones de más riesgo acierta el 45 %; al azar sería 23,7 % |
| Regresión (Lasso) | ventas esperadas del cantón | compras, importaciones, ventas del año anterior, mes y grupo de cantones | error mediano de 6,7 % |

## Preguntas de negocio y gráficos que las responden

### ¿Cuánto se venderá en 2026? (P2)

Se compararon seis modelos. **SARIMA** fue el que menos se equivocó en 2025, seguido de Random Forest. El máximo de 2026 sería en diciembre y el mínimo en febrero.

![Pronóstico de ventas de 2026](docs/img/pronostico.png)

![Prueba de los modelos con 2025](docs/img/prueba_modelos.png)

Con el panel del cuaderno 08 se repite el pronóstico para **cualquier cantón y variable**:

![Panel de pronósticos con filtros](docs/img/panel_pronosticos.png)

### ¿Cuánto se exporta e importa, y qué cantones lo concentran? (P15)

En promedio se exportan **497 millones de UP al mes** y se importan **523**. Las exportaciones subieron un 44 % entre 2023 y 2025.

![Promedio mensual de exportaciones e importaciones](docs/img/promedios_comercio_exterior.png)

En la pirámide, Guayaquil se inclina hacia las importaciones; Durán, Samborondón y Yaguachi, hacia las exportaciones.

![Pirámide de exportaciones e importaciones por cantón](docs/img/piramide_comercio_exterior.png)

### ¿Qué relación hay entre compras y ventas? (P12)

Es casi proporcional: si un cantón compra un 10 % más, vende cerca de un 10 % más. Los puntos alejados de la recta son meses para examinar.

![Regresión lineal entre compras y ventas](docs/img/regresion.png)

### ¿Qué cantones venden más y cuáles crecen o caen? (P4 a P8)

El mapa de la izquierda muestra las ventas de 2025; el de la derecha, su cambio frente a 2024. Balzar y Santa Lucía son los que más caen.

![Mapas de ventas y variación por cantón](docs/img/mapa.png)

### ¿Cómo cambia cada mes frente al año anterior? (P3 y P9)

Solo dos meses cayeron, enero y junio de 2024. Todos los meses de 2025 crecieron.

![Variación interanual mensual](docs/img/variacion_mensual.png)

### ¿Qué cantones tienen más riesgo de vender menos? (P13)

Probabilidad de que las ventas de enero de 2026 sean menores que las de enero de 2025, según Random Forest.

![Riesgo de caída en enero de 2026](docs/img/riesgo.png)

### ¿Qué cantones vendieron distinto de lo esperado? (P14)

Yaguachi vendió un 21 % menos de lo que el modelo esperaba en 2025 y Balao, un 20 % más.

![Ventas reales frente a esperadas en 2025](docs/img/real_esperado.png)

## Estructura del repositorio

```
notebooks/      cuaderno 00 (proyecto final), 01 a 05 y 08 (detalle), 06 y 07 (prácticas)
datos/
  sri/          CSV originales del SRI 2023, 2024 y 2025 y su diccionario
  geo/          límites de los cantones
  procesados/   resultados de los cuadernos: datos limpios, pronósticos, riesgo, alertas y reglas
docs/           artículo científico en Word y PDF
docs/img/       figuras de este README, extraídas de los cuadernos
herramientas/   preparar_geo.py (mapa), imagenes_readme.py (figuras del README) y figuras_articulo.py (figuras del artículo)
```

## Prácticas de la asignatura

| Práctica | Contenido | Abrir |
|---|---|---|
| 7.3-06 | No supervisado: evolución y comercio exterior, correlación, clustering, componentes principales y asociación | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/06_Practica6_Mineria_Descriptiva_SRI.ipynb) |
| 7.3-07 | Supervisado: clasificación (8 modelos en Python y 2 en R), regresión de ventas y series de tiempo con filtros | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Eliannv/Proyecto-SRI-GOOGLE-COLAB/blob/main/notebooks/07_Practica7_Mineria_Predictiva_SRI.ipynb) |

## Fuentes de datos

- **SRI, Ventas y compras (formulario 104)**, Portal de Datos Abiertos Ecuador, licencia CC BY 4.0: <https://datosabiertos.gob.ec/dataset/?organization=sri-servicio-de-rentas-internas>. Los CSV son copias exactas de la edición descargada el 4 de octubre de 2026; el cuaderno 01 lo comprueba con su huella SHA-256.
- **geoBoundaries** (Runfola et al., 2020): límites de los cantones (INEC / OCHA ROLAC, CC BY 3.0 IGO).

## Ejecutar fuera de Colab

```
git clone https://github.com/Eliannv/Proyecto-SRI-GOOGLE-COLAB.git
pip install -r requirements.txt
```

Orden de ejecución: 01 → 02 → 03 → 08 → 04 → 05. El cuaderno 00 se ejecuta por separado.
