# Replay · Un webhook repetido no siempre es un duplicado

[Ejecutar en Colab](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/lab/replay.ipynb) · [Código](replay.py) · [Pruebas](test_replay.py) · [Jugar](../turno/inicio.md)

![Secuencia de cinco entregas](../assets/green-replay-console.svg)

Un servicio de mensajería puede repetir un evento cuando pierde la confirmación. Esta simulación ilustra dos decisiones independientes. Primero se compara un importe extraído con el valor del CRM. Al guardar, un diccionario de Python conserva el primer mensaje de cada identificador.

| Entrega | ID | Factura (COP) | CRM (COP) | Resultado |
| --- | --- | ---: | ---: | --- |
| 1 | W-41 | 72.000.000 | 72.000.000 | MATCH · coinciden los importes |
| 2 | W-42 | 83.910.000 | 83.190.000 | REVIEW · revisar una diferencia de 720.000 |
| 3 | W-42 | 83.910.000 | 83.190.000 | DUPLICATE · repetición idéntica |
| 4 | W-43 | Sin dato | 68.000.000 | MISSING · falta la lectura |
| 5 | W-41 | 71.000.000 | 72.000.000 | CONFLICT · mismo ID, datos distintos |

## Ejecución local

Con Python 3.10 o posterior, desde la raíz del repositorio:

```sh
python lab/replay.py
python -m unittest discover -s lab -v
```

Para convertir el conflicto en un duplicado, cambia el último importe de factura a 72_000_000 en la muestra de **replay.py** y repite la ejecución. La última fila pasa a DUPLICATE. El diccionario conserva tres eventos en ambos casos.

## Qué garantiza la demo

El primer registro queda intacto. Si se repite su ID, el programa compara los dos importes con el original y devuelve un resultado al llamador. Los montos son enteros positivos en COP o valores ausentes. La coincidencia de importes por sí sola nunca autoriza pagos.

El ejemplo usa una sola fuente, un diccionario en memoria. Cada ejecución empieza de cero. Los importes simulan la salida de un extractor. No se consulta un modelo de IA ni se envían datos a servicios externos desde el script. Tampoco se crean órdenes reales.

En una integración con varios proveedores usaría una clave compuesta por proveedor e ID. Para conservar las alertas después de un reinicio, guardaría los conflictos en almacenamiento persistente. Las pruebas cubren repeticiones secuenciales, sin simular concurrencia ni entrega de mensajes a terceros.

[Volver al perfil](https://github.com/iamjuradx)

## Variante para n8n · JavaScript

[Ver el nodo Code](route-n8n.js) · [Pruebas locales](test-route.cjs)

La variante compara importes por ítem. A diferencia del ejemplo Python, no conserva estado entre mensajes. Para probarla, pega el contenido en un nodo Code de JavaScript en modo **Run Once for All Items**. Ejemplo de entrada ficticia:

```json
{"event_id":"W-42","invoice_cop":83910000,"crm_cop":83190000}
```

El resultado contiene la referencia y la ruta REVIEW. Un nodo Switch puede separar MATCH (coincidencia), REVIEW (diferencia), MISSING (dato ausente) e INVALID (formato incorrecto). Ninguna ruta autoriza pagos.

Para comprobar la lógica sin n8n, ejecuta `node --test lab/test-route.cjs` desde la raíz con Node.js 20 o posterior. Las pruebas simulan la entrada del nodo.
