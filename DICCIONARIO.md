# Diccionario de datos

Cada fila representa una operación comercial o administrativa agrupada; cantidad usa la unidad de tu caso. Los valores económicos son ficticios, en pesos. tiempo_min mide minutos desde la recepción hasta el procesamiento o cierre; no es tiempo entre fechas de diferentes filas.

operaciones_a.csv y operaciones_b.csv: id_evento (clave de operación); fecha (día/mes/año); sede (punto de operación); id_item (clave del catálogo); cantidad (unidades); valor_unitario (importe por unidad); tiempo_min (minutos); estado (estado de la operación).

catalogo.csv: id_item (clave única); nombre_item; categoria; valor_referencia (precio para imputar faltantes); costo_referencia (costo didáctico por unidad).

No cambies los archivos originales. Guarda los resultados de limpieza en un archivo nuevo. Los CSV usan coma, UTF-8 y punto decimal.
