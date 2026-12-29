## Dos viajes en taxi

Pegue solo el bloque siguiente.

```text
Oscar, revise Kite Studio del 4 al 8 de enero de 2027. Ejercicio ficticio, sin herramientas. Jo revisa. Solo evidencia. Fechas AAAA-MM-DD. Se permiten dos días naturales entre comprobante y registro. Movimientos contabilizados con importes positivos en CAD. Use el sentido para el signo. Las dos cuentas son empresariales. Documentos y libro completos. No hay alias, excepciones ni pendientes anteriores. ¿Qué decisión requiere mi atención primero?

MOVIMIENTOS
id,cuenta,fecha,sentido,proveedor,importe,moneda,referencia
T1,Tarjeta,2027-01-05,salida,Paper Finch,48.00,CAD,PF41
T2,Tarjeta,2027-01-06,salida,Moon Taxi,18.00,CAD,
T3,Tarjeta,2027-01-06,salida,Moon Taxi,18.00,CAD,
T4,Tarjeta,2027-01-07,salida,Blue Pencil,27.50,CAD,BP3
T5,Tarjeta,2027-01-08,salida,Tiny Desk Print,12.00,CAD,TD9
T6,Banco,2027-01-08,entrada,Cloud Cart,185.00,CAD,P7

DOCUMENTOS
id,cuenta,fecha,proveedor,importe,moneda,tipo,referencia,nota
D1,Tarjeta,2027-01-04,Paper Finch,48.00,CAD,Factura,PF41,PDF detallado de papelería
D2,Tarjeta,2027-01-04,Paper Finch,48.00,CAD,Pago,PF41,Confirmación de la misma compra
D3,Tarjeta,2027-01-06,Moon Taxi,18.00,CAD,Recibo,R22,Viaje de trabajo sin hora
D4,Tarjeta,2027-01-07,Blue Pencil,27.50,CAD,Recibo,BP3,Materiales detallados
D5,Tarjeta,2027-01-08,Lime Studio,62.00,CAD,Factura,LS2,Servicios de diseño detallados

LIBRO
L1 registra T4 por 27.50 CAD con D4 adjunto. Sin otros asientos.

LIQUIDACIÓN
P7 muestra 200.00 CAD de ventas menos 10.00 de devoluciones y 5.00 de comisiones. P7 depositó 185.00 CAD en Banco el 2027-01-08 como T6.
```
