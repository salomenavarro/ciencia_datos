# PR-11 · Planes y servicios de un gimnasio

**Aprendiz:** SALOME NAVARRO PINEDA

**Organización ficticia:** Gimnasio En Movimiento

**Tiempo sugerido:** 240 minutos. Trabajo individual.

## Situación problema

La administración necesita revisar su mezcla de planes y la carga de atención de sus sedes. Los registros comerciales contienen pagos confirmados, anulaciones y reversos. No incluyen asistencia diaria, por lo que la venta no equivale a retención.

## Decisión que debes sustentar

Recomienda cambios en la oferta y en la atención por sede; indica qué datos adicionales pedirías para estudiar retención de usuarios.

**Unidad de cantidad:** meses o sesiones del plan. **Estado activo:** Pagado. **Tiempo objetivo:** 30 min. **Umbral de cantidad:** 4.

## Reglas comunes

1. Lee los tres CSV con separador coma, codificación UTF-8 y punto decimal. Concatena operaciones_a y operaciones_b en ese orden, sin ordenar antes de depurar.
2. Cuenta los duplicados por id_evento y conserva la primera aparición de cada identificador (keep='first'). No cuentes esos duplicados como registros rechazados por calidad.
3. Quita espacios de sede y estado. Compara estados sin distinguir mayúsculas. Sustituye las sedes vacías por 'Sin registro'.
4. Convierte fecha con formato explícito %d/%m/%Y y errors='coerce'; convierte cantidad, valor_unitario y tiempo_min a números. Une el catálogo por id_item mediante un left merge many_to_one.
5. Imputa solamente los valor_unitario faltantes con valor_referencia del catálogo. Un precio negativo no es un faltante y no debe imputarse.
6. Después de deduplicar, rechaza una fila si fecha es inválida, id_item no existe en el catálogo, cantidad es nula o <= 0, valor_unitario es nulo o < 0, o tiempo_min es nulo o < 0. Cuenta cada fila rechazada una sola vez, aunque tenga varios errores.
7. Las filas válidas incluyen los tres estados. Para indicadores comerciales y de tiempo usa exclusivamente las filas válidas con el estado activo indicado en tu caso. No restes ni sumes anulaciones o devoluciones a ese conjunto.
8. Crea importe = cantidad * valor_unitario, costo_total = cantidad * costo_referencia y margen = importe - costo_total. No redondees filas intermedias; redondea únicamente respuestas finales a dos decimales.
9. Crea nivel con prioridad de reglas: 'Crítica' si tiempo_min > tiempo objetivo; si no, 'Alta' si cantidad >= umbral de cantidad; en otro caso, 'Normal'. Aplica np.select, np.where o una función equivalente y explica el orden de las condiciones.
10. En empates, elige la categoría en orden alfabético ascendente y el mes más antiguo. El mes debe informarse como YYYY-MM. Todos los datos son ficticios; no afirmes causalidad sin evidencia adicional.

## Actividades

1. Formula la pregunta de negocio, dos hipótesis verificables y las limitaciones del conjunto de datos.
2. Carga, concatena e inspecciona los tres archivos. Presenta info(), describe(), una Series de faltantes e informe antes/después de la limpieza.
3. Aplica todas las reglas de calidad de esta guía y justifica la imputación y el descarte. Conserva trazabilidad de cuántas filas se afectan.
4. Usa loc e iloc en dos selecciones documentadas. Implementa filtros con &, |, ~ e isin; incluye el filtro de sede Centro y cantidad >= 4.
5. Construye importe, costo_total, margen y nivel; demuestra una transformación condicional con np.select, np.where o apply.
6. Usa groupby con varias agregaciones y pivot_table por sede y categoría. Crea un resumen mensual, usa melt y reconstruye una tabla con pivot a partir de claves únicas.
7. Presenta al menos dos gráficos con títulos y unidades. Separa registros activos de anulaciones/devoluciones y explica qué comparaciones son válidas.
8. Construye un reporte en Streamlit con filtros por sede, categoría y rango de fechas; sus indicadores y visualizaciones deben cambiar con los filtros.
9. Exporta datos_limpios.csv, resumen.json y reporte.html; incluye notebook.ipynb, app.py y README con instrucciones de ejecución. Si no despliegas el reporte, entrega el código y evidencia de su funcionamiento local.
10. Responde los diez puntos de verificación y presenta dos recomendaciones cuantificadas para la decisión de tu caso. Entrega un enlace de lectura a la carpeta o repositorio con tus evidencias.

## Diez respuestas verificables · 60 puntos

- **Duplicados eliminados por id_evento:** Número de filas duplicadas que eliminaste al concatenar ambos archivos. (6 puntos)
- **Filas únicas rechazadas por calidad:** Después de deduplicar, ¿cuántas filas incumplen al menos una regla de calidad? (6 puntos)
- **Filas válidas después de la limpieza:** Incluye todos los estados; excluye duplicados y registros rechazados. (6 puntos)
- **Operaciones válidas en estado Pagado:** Cantidad de filas del conjunto analítico, únicamente con estado Pagado. (6 puntos)
- **Filtro: Centro y cantidad >= 4:** Dentro del conjunto analítico, cuenta las filas de sede Centro con cantidad >= 4. (6 puntos)
- **Importe total del conjunto analítico:** Suma de cantidad * valor_unitario para el estado activo, después de limpiar e imputar. Informa pesos con dos decimales, sin separadores de miles. (6 puntos)
- **Promedio de tiempo de procesamiento:** Promedio simple de tiempo_min en las operaciones activas; no ponderes por cantidad. Redondea a dos decimales. (6 puntos)
- **Operaciones críticas: tiempo > 30 min:** Cantidad de operaciones activas cuyo nivel es Crítica por superar 30 minutos. (6 puntos)
- **Categoría con mayor importe:** Nombre de la categoría con mayor suma de importe en el conjunto analítico. (6 puntos)
- **Mes con mayor importe:** Mes del mayor importe del conjunto analítico. Usa el formato YYYY-MM. (6 puntos)

## Revisión docente · 40 puntos

- **Código y reproducibilidad, 10 puntos:** Notebook ejecutable de principio a fin; carga, concat, limpieza documentada, merge validado, loc/iloc y transformaciones correctas. 0: sin evidencia; 5: funciona parcialmente; 10: completo, claro y reproducible.
- **Análisis y decisiones, 10 puntos:** Agrupaciones y análisis temporal consistentes; dos recomendaciones cuantificadas, justificación del tratamiento de datos y reconocimiento de límites. 0: sin análisis; 5: conclusiones poco sustentadas; 10: decisiones verificables y prudentes.
- **Reporte interactivo, 10 puntos:** Aplicación con filtros por sede, categoría y fechas; indicadores y al menos dos visualizaciones coherentes. 0: ausente; 5: filtros o visualizaciones incompletos; 10: reporte funcional y documentado.
- **Exportación y comunicación, 10 puntos:** CSV limpio, resumen JSON, reporte HTML, tabla dinámica y transformación melt/pivot; README con ejecución y presentación. 0: sin entregables; 5: entrega parcial; 10: archivos completos, consistentes y comprensibles.

La plataforma informa inmediatamente el resultado automático sobre 60. La nota final sobre 100 y su equivalencia sobre 5 se publican cuando el docente revisa las evidencias (40 puntos). No se ejecuta ni se califica automáticamente tu código.
