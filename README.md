# PR-11 · Planes y servicios de un gimnasio — Gimnasio En Movimiento

**Aprendiz:** Salomé Navarro Pineda  
**Programa:** Análisis y Desarrollo de Software (ADSO)

## Descripción del caso
Análisis exploratorio, limpieza, transformación y reporte interactivo sobre operaciones comerciales de planes y servicios del **Gimnasio En Movimiento** (julio a septiembre de 2026), utilizando **pandas**, **numpy** y **streamlit**. El conjunto analítico principal corresponde a las operaciones válidas en estado **Pagado**, sin confundir facturación con asistencia diaria o retención.

## Archivos incluidos en la entrega
* `notebook.ipynb`: desarrollo paso a paso de carga, inspección, limpieza, imputación, selecciones, agrupaciones, remodelación, respuestas de verificación, exportación y recomendaciones.
* `app.py`: aplicación interactiva en Streamlit con filtros por sede, categoría y rango de fechas, indicadores clave, gráficos con unidades y descarga de CSV filtrado.
* `datos_limpios.csv`: conjunto analítico limpio y filtrado en estado `Pagado` (159 filas).
* `resumen.json`: trazabilidad de limpieza, las 10 respuestas de verificación y comparación descriptiva por estado.
* `reporte.html`: reporte HTML con respuestas de verificación y tabla pivote de importe por sede y categoría (COP).
* `requirements.txt`: dependencias del proyecto (`pandas`, `numpy`, `streamlit`).

## Instrucciones de ejecución local
1. Ubícate en la carpeta del proyecto y activa tu entorno virtual:
   ```powershell
   cd C:\Users\salom\Downloads\b11
   .\venv\Scripts\Activate.ps1
