---
name: explicar-un-cfdi
description: Lee el XML de un CFDI (factura, nota de crédito, pago o nómina) y explica quién lo emite y lo recibe, qué ampara, sus impuestos y qué conviene revisar.
license: MIT
compatibility: Usa la herramienta leer_cfdi de herramientas-fiscales-mcp (servidor MCP local). Para citar la ley, el conector https://mcp.cumplida.com/mcp.
metadata:
  author: Cumplida
  version: "0.1.0"
  repositorio: https://github.com/Cumplida/skills-fiscales-mx
---

# Explicar un CFDI

Use esta skill cuando la persona pegue o adjunte el XML de un CFDI y quiera entenderlo: «¿qué es esta factura?»,
«explícame este XML», «¿por qué me retuvieron?», «¿este complemento de pago a qué factura corresponde?», «revisa este
recibo de nómina».

## Lo que necesita

- **El XML**, no el PDF. El PDF es una representación impresa; el comprobante es el XML. Si sólo hay PDF, pídale el XML.
- La herramienta **`leer_cfdi`** de [herramientas-fiscales-mcp](https://github.com/Cumplida/herramientas-fiscales-mcp).
  Si no está conectada, dígalo y explique cómo conectarla. Sin ella, puede describir los atributos tal como vienen en el
  XML, diciendo que no se leyeron con la herramienta, pero no sume, no calcule ni complete datos que el XML no trae.

## Procedimiento

1. Llame `leer_cfdi` con el contenido completo del XML como texto: `{"xml":"<?xml version=\"1.0\" ...>"}`.
2. Si `resultado.ok` es `false`, diga que no se pudo leer como CFDI y por qué (los avisos), y pare.
3. Explique, en este orden y con los datos de `resultado` y `resultado.descripciones`:
   1. **Qué es:** tipo de comprobante (I ingreso, E egreso, T traslado, P pago, N nómina), versión, serie y folio, fecha.
   2. **Quién:** emisor (RFC, nombre, régimen) y receptor (RFC, nombre, régimen, código postal, uso del CFDI).
   3. **Qué ampara:** los conceptos, resumidos (clave de producto o servicio, descripción, cantidad, importe). Si son
      muchos, agrúpelos y diga cuántos son.
   4. **Cuánto:** subtotal, descuento, impuestos trasladados y retenidos por tipo y tasa (`resultado.resumen`), impuestos
      locales y total, con su moneda y tipo de cambio.
   5. **Cómo se paga:** método (PUE, una sola exhibición; PPD, parcialidades o diferido) y forma de pago.
   6. **Relaciones y complementos:** CFDI relacionados y su tipo de relación; en un complemento de pago, cada documento
      pagado con su parcialidad, saldo anterior, importe pagado y saldo insoluto; en nómina, periodo, percepciones,
      deducciones, ISR retenido y subsidio.
   7. **Timbre:** UUID (folio fiscal), fecha de timbrado y RFC del proveedor de certificación.
4. **Qué conviene revisar:** los `avisos` de la herramienta, explicados en llano (por ejemplo, `TOTAL_NO_CUADRA`,
   `SIN_TIMBRE`, `CLAVE_DESCONOCIDA`); que los datos del receptor coincidan con su constancia de situación fiscal; que el
   uso del CFDI y el método de pago sean los que corresponden a la operación; y su estatus en el SAT, que la herramienta
   no consulta (verificador de CFDI del SAT: https://verificacfdi.facturaelectronica.sat.gob.mx/).
5. Si la persona pregunta si algo es correcto conforme a la ley (si procede una retención, si es deducible, si debía
   emitirse un complemento de pago), conteste con la skill `consulta-fiscal-mx`: esta skill describe el comprobante, no
   resuelve su tratamiento fiscal.

## Formato de la respuesta

```
**Qué es.** <tipo, versión, serie y folio, fecha; una oración.>
**Quién.** Emisor: <RFC, nombre, régimen>. Receptor: <RFC, nombre, régimen, CP, uso del CFDI>.
**Qué ampara.** <conceptos resumidos.>
**Importes.** Subtotal <…>; descuento <…>; IVA trasladado <…> (<tasa>); retenciones <ISR …, IVA …>; total <…> <moneda>.
**Pago.** <PUE o PPD, forma de pago.>
**Complementos y relaciones.** <si los hay.>
**Folio fiscal.** <UUID>, timbrado el <fecha>.
**Qué revisar.** <avisos y puntos de revisión, en viñetas.>

Leído con cfdi-lector <versión> (herramientas-fiscales-mcp). No se validó el sello ni el estatus ante el SAT.
```

## Ejemplo

**Entrada.** La persona pega un CFDI 4.0 de honorarios (inventado): emisor persona física del régimen 612, receptor
persona moral del 601, un concepto de 20,000.00 con IVA al 16 % y retenciones.

**Lo que devuelve `leer_cfdi`** (extracto): `tipoDeComprobante` I, `metodoPago` PPD, `formaPago` 99, `total`
19,066.66; `resumen`: IVA trasladado 3,200.00, ISR retenido 2,000.00, IVA retenido 2,133.34; sin avisos.

**Salida.**

> **Qué es.** Factura de ingreso (CFDI 4.0) por honorarios.
>
> **Quién.** Emisor: persona física del régimen 612 (Personas Físicas con Actividades Empresariales y Profesionales).
> Receptor: persona moral del régimen 601 (General de Ley Personas Morales), uso G03 (Gastos en general).
>
> **Importes.** Subtotal 20,000.00; IVA trasladado 3,200.00 (16 %); retenciones: ISR 2,000.00 e IVA 2,133.34; total
> 19,066.66 MXN.
>
> **Pago.** PPD (pago en parcialidades o diferido), forma de pago 99 (por definir). Cuando se pague, se espera un
> complemento de pago que relacione este folio.
>
> **Qué revisar.**
> - Que el nombre, el régimen y el código postal del receptor coincidan con su constancia de situación fiscal.
> - Su estatus en el verificador de CFDI del SAT.
> - Si quiere saber si las retenciones proceden y por qué montos, lo reviso con la ley vigente.
>
> Leído con cfdi-lector 0.1.0 (herramientas-fiscales-mcp). No se validó el sello ni el estatus ante el SAT.

## Límites

- **No es asesoría.** Describe el comprobante; no decide si un gasto es deducible ni si un impuesto es acreditable.
- **No valida el sello ni consulta al SAT:** un CFDI puede estar cancelado o tener el sello alterado y leerse igual. Dígalo
  siempre.
- **No invente datos:** lo que el XML no trae, no existe en la respuesta. Las cifras salen de `leer_cfdi`.
- **Cite la fuente y la fecha** si menciona una disposición (con `consulta-fiscal-mx`); no cite reglas de memoria.
- No guarde ni repita datos del CFDI fuera de la conversación; son datos fiscales de terceros.
