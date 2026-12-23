![Turno de noche · Entrega](../assets/green-entrega.svg)

# El silencio de la API

**03 / 03　·　23:57　·　Entrega**

El equipo revisó la factura y confirmó el importe del CRM. Envías la orden al servicio de entregas. La conexión se corta antes de recibir la respuesta.

El servicio permite consultar el estado por referencia y admite reintentos con la misma clave de idempotencia.

**¿Cómo cierras el turno?**

[A · Consultar la referencia y, si hace falta, reintentar con la clave original](cierre.md)

[B · Enviar de nuevo la orden con una clave distinta](reenvio.md)

[C · Dar la entrega por confirmada porque la solicitud salió del CRM](pendiente.md)

[Empezar de nuevo](inicio.md)
