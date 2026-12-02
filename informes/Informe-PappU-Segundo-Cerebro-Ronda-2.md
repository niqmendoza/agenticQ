# PappU · Segunda ronda del segundo cerebro funcional

**2 de diciembre de 2026 · PappU `d6e4b02ee8235702a91c7a6ce17a5324719eb01d`**

La etapa de creación tardó cerca de la mitad con los mismos insumos. En consumo, el encargo normal recuperó los ocho criterios con menos contexto. En el encargo ampliado, que repite los mismos criterios en varios recorridos, la recuperación subió de 12 a 56 de 64 solicitudes bajo el mismo presupuesto. El caso HTML de la primera ronda ahora se publica con su vínculo técnico declarado, sin volver a escribir selectores ni pasos en cada caso.

## Comparación

Medí cinco repeticiones por paquete con copias aisladas, mismo commit, mismas fuentes e historias, presupuesto de 16.000 caracteres y orden alternado. La prueba ampliada usa 24 recorridos que comparten ocho criterios únicos. Los tiempos son medianas locales de los comandos e incluyen su arranque. Los cuatro Markdown funcionales son idénticos entre las dos publicaciones.

| Medida | V10 de la primera ronda | V10 con las mejoras | Resultado |
| --- | ---: | ---: | --- |
| Creación completa de 00, incluida lectura de fuentes | 1.110 ms | 557 ms | **−49,8%** |
| Invocaciones para recuperar los mismos 12 fragmentos | 12 | 1 | Un lote conserva los 12 fragmentos |
| Contexto de lectura de fuentes | 52.190 caracteres | 10.967 caracteres | **−79,0%** |
| Tiempo de lectura de fuentes | 611 ms | 55 ms | **−91,1%** |
| Consumo del encargo normal | 12.640 caracteres | 11.718 caracteres | **−7,3%**, con 8 de 8 criterios en ambas corridas |
| Tiempo de consumo normal | 62 ms | 63 ms | Similar en estas repeticiones |
| Consumo del encargo ampliado | 12 de 64 solicitudes resueltas | 56 de 64 solicitudes resueltas | **44 solicitudes más** bajo el mismo tope |
| Publicación 02 con el mismo diseño mínimo de HTML | 0 casos, 0 de 5 corridas publicaron | 1 caso, 5 de 5 corridas publicaron | Reutilizó los controles, pasos y verificaciones del vínculo |

Los caracteres de 00 incluyen los metadatos de las fuentes. El lote evita repetir su inventario en cada consulta. En 01 los recorridos hacen referencia a una definición y un extracto por criterio compartido; el caso aprobado y sus citas siguen disponibles en `reglas.json`. En la carga ampliada quedaron ocho solicitudes sin contexto. La reducción de caracteres mide el tamaño del material publicado por los scripts. Los tokens nativos quedan pendientes de instrumentar.

[Mediciones individuales, medianas y huellas](piloto-pappu-funcional/ronda2/medicion/medicion.json) · [Contexto ampliado de referencia](piloto-pappu-funcional/ronda2/medicion/antes/encargo_compartido/analisis.json) · [Contexto ampliado nuevo](piloto-pappu-funcional/ronda2/medicion/despues/encargo_compartido/analisis.json)

## Caso HTML

El vínculo incorpora selectores citados contra el commit, acciones Playwright, comprobaciones de la descarga y la preparación requerida de la presentación sintética. El perfil de sesión sigue siendo un insumo del entorno. El caso quedó en el CSV de 12 columnas con `Pending Revision`, con trazabilidad hacia el criterio aprobado y la huella del vínculo. El diseño sigue parcial porque los criterios restantes de los tres recorridos requieren validación. La medición compara la publicación estática. La ejecución contra PappU queda para un entorno con el perfil, la cuenta de QA y la fixture preparados.

[Vínculo técnico](piloto-pappu-funcional/ronda2/insumos/vinculos.json) · [CSV publicado](piloto-pappu-funcional/ronda2/medicion/despues/casos/casos-qa.csv) · [Trazabilidad](piloto-pappu-funcional/ronda2/medicion/despues/casos/trazabilidad-funcional.json)

## Repetir para reportar mejoras

El comparador guarda los resultados individuales, las medianas y las huellas de versiones e insumos. Para repetir esta ronda, usá el mismo manifiesto. En otro equipo, indicá en el perfil la ubicación del checkout de PappU con ese commit. Para comparar dos versiones que ya soportan los lotes y vínculos, agregá `--antes-actualizado`.

~~~sh
python v10/scripts/medir_piloto_funcional.py \
  --antes informes/piloto-pappu-funcional/ronda2/referencia-v10-ronda1.zip \
  --despues v10/Agentic-QC-V10.zip \
  --insumos informes/piloto-pappu-funcional/ronda2/insumos/config.json \
  --salida informes/piloto-pappu-funcional/ronda2/medicion-repetida \
  --repeticiones 5
~~~

[Manifiesto del piloto](piloto-pappu-funcional/ronda2/insumos/config.json) · [Guía de medición](../v10/00-creacion-segundo-cerebro/MEDICION.md#comparar-paquetes-del-harness)
