# ¿Qué pasa si la IA y el CRM se equivocan igual?

**Laboratorio de evaluación de extracción documental · Python + OpenAI Responses API**

Una factura dice **83.910.000 COP**. El CRM indica **83.190.000 COP**. Si un extractor lee también 83.190.000, una comparación automática devuelve MATCH y oculta una diferencia de **720.000 COP**.

[Probar en Colab sin clave](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/eval/demo.ipynb) · [Prompt para ChatGPT](prompt.txt) · [Código](check.py) · [Pruebas](test_check.py)

## Cómo funciona

1. El modelo recibe solo los identificadores y textos sintéticos de seis facturas. No ve los importes del CRM ni las etiquetas de referencia.
2. Python valida la estructura de la respuesta, los identificadores y los importes. Rechaza registros faltantes, duplicados o de tipo incorrecto.
3. El evaluador compara la extracción con el CRM y, por separado, con la referencia conocida. Una coincidencia falsa ocurre cuando el importe coincide con el CRM pero difiere de la referencia.

Hay ejemplos de subtotales, abonos, texto ilegible, importes contradictorios y una instrucción engañosa incluida en una nota. Si falta evidencia suficiente, la salida esperada es `null`.

## Tres maneras de probarlo

- **Sin API.** En Colab ejecuta las celdas en orden. También puedes ejecutar `python eval/check.py` en la raíz con Python 3.10 o superior. La respuesta de ejemplo contiene dos errores deliberados. Sus 4/6 aciertos y una coincidencia falsa ilustran la métrica y no representan el rendimiento de GPT.
- **Con ChatGPT.** Pega el contenido de [prompt.txt](prompt.txt) en un chat nuevo. Copia solo el JSON resultante en la última celda de Colab o guárdalo en un archivo local y ejecuta `python eval/check.py --file respuesta.json`.
- **Con API.** Configura `OPENAI_API_KEY` en tu entorno local. Ejecuta `python eval/check.py --live` para realizar una solicitud facturable a GPT-4.1 mini con salida estructurada. No compartas la clave ni la subas al repositorio.

Pruebas locales sin conexión: `python -m unittest discover -s eval -v`. La prueba de transporte usa una respuesta simulada.

## Alcance

El ejercicio evalúa texto sintético, sin OCR ni acceso a un CRM real. Los seis casos no permiten estimar precisión en producción. En un flujo real habría que obtener etiquetas mediante revisión independiente y ampliar la muestra. Ningún resultado autoriza pagos ni modifica sistemas externos.

[Documentación de salidas estructuradas](https://developers.openai.com/api/docs/guides/structured-outputs/) · [Créditos](../CREDITS.md)
