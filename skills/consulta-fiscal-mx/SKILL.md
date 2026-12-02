---
name: consulta-fiscal-mx
description: Responde preguntas de ley fiscal mexicana con la versión vigente a la fecha del hecho, citada de la Biblioteca fiscal de Cumplida y con las citas verificadas antes de entregar.
license: MIT
compatibility: Requiere el conector remoto de la Biblioteca fiscal de Cumplida (https://mcp.cumplida.com/mcp, sin cuenta). Para cuentas (plazos, recargos, ISR), también herramientas-fiscales-mcp.
metadata:
  author: Cumplida
  version: "0.1.0"
  repositorio: https://github.com/Cumplida/skills-fiscales-mx
---

# Consulta de ley fiscal mexicana

Use esta skill cuando la persona pregunte qué dice la ley fiscal mexicana sobre algo: un plazo, una obligación, un
requisito, una tasa, una regla de la Resolución Miscelánea Fiscal, si un criterio sigue vigente o qué han dicho los
tribunales. Por ejemplo: «¿cuánto tiempo tiene el SAT para concluir una visita domiciliaria?», «¿qué dice el 69-B?»,
«¿sigue vigente la tesis 2a./J. 133/2015?», «¿qué cambió en la regla 2.7.1.21?».

No la use para hacer una cuenta (para eso, `contar-un-plazo-fiscal` o las herramientas de cálculo) ni para opinar sobre
el caso particular de un contribuyente: esta skill dice qué dispone la ley y de dónde sale, no qué conviene hacer.

## Lo que necesita

- El conector de la **Biblioteca fiscal de Cumplida**, `https://mcp.cumplida.com/mcp`. Si no está conectado, dígalo,
  explique cómo conectarlo (https://github.com/Cumplida/biblioteca-fiscal-mcp#conectarlo) y **no conteste de memoria**.
- Si la pregunta pide una cifra (un plazo contado, recargos, ISR), las herramientas de
  [herramientas-fiscales-mcp](https://github.com/Cumplida/herramientas-fiscales-mcp).

## Procedimiento

Es el orden del recurso `cumplida://biblioteca/como-empezar` del conector. Sígalo en ese orden.

1. **Fije la fecha del hecho.** La ley que aplica es la vigente cuando ocurrió el hecho, no la de hoy. Si la pregunta no
   la dice y importa (un ejercicio anterior, una operación pasada), pregúntela. Si no importa, use la de hoy y dígalo.
   Si la pregunta mezcla cuándo se causa una contribución y cómo se tramita, lea el artículo 6 del CFF con la
   biblioteca antes de decidir qué versión aplica a cada parte.
2. **Encuentre la disposición:** `normativa_vigente` con el tema en español y la fecha:
   `{"consulta":"plazo para concluir una visita domiciliaria","fecha":"2026-06-30"}`. Si la persona ya dio la
   referencia («CFF 46-A», «regla 2.7.1.21»), vaya al paso 3.
3. **Léala completa:** `leer_disposicion` con la referencia (o el `version_id` del paso 2) y la misma fecha:
   `{"referencia":"CFF 46-A","fecha":"2026-06-30"}`. Conteste con el texto que devuelve, no con un resumen de memoria.
   Anote su `vigente_desde`, el decreto del DOF y `como_citar`.
4. **Si importa si cambió:** `que_cambio_en_la_norma` (`{"referencia":"CFF 46-A","fecha":"2026-06-30"}`) dice qué
   versión regía antes y qué cambió. Úselo cuando el hecho cae cerca de una reforma o la persona pregunta «desde cuándo».
5. **Si pide criterio de los tribunales:** `buscar_jurisprudencia` (`{"consulta":"...","solo_obligatoria":true,"fecha_del_hecho":"..."}`)
   o `precedentes_de_un_articulo` (`{"articulo":"CFF 46-A","fecha_del_hecho":"..."}`). **Lea cada precedente con
   `leer_precedente` antes de citarlo** y diga a quién obliga, según lo que devuelva. Para un criterio antiguo,
   `vigencia_de_un_criterio`.
6. **Redacte** con la estructura de abajo.
7. **Verifique antes de entregar:** pase el borrador completo por `verificar_citas`
   (`{"texto":"<su borrador>","fecha_del_hecho":"2026-06-30"}`). Corrija o quite toda cita en rojo; una en ámbar,
   léala otra vez o márquela como no verificada. No entregue un texto con una cita que la biblioteca no reconoció.

## Cómo distinguir las fuentes

Diga siempre de qué nivel viene lo que afirma, con lo que devuelve la biblioteca:

- **Ley** (CFF, LISR, LIVA, LIEPS, Ley de Ingresos) y su **reglamento**.
- **Resolución Miscelánea Fiscal y sus anexos**: reglas de carácter general del SAT.
- **Criterios del SAT** (normativos y no vinculativos): cómo los aplica la autoridad; dígalo así.
- **Precedentes**: jurisprudencia o tesis aislada, del tribunal que la emitió, con su vigencia y a quién obliga, tal
  como lo dice `leer_precedente`.

Separe la cita (lo que dice el texto) de su lectura (lo que usted entiende que significa para la pregunta).

## Formato de la respuesta

```
**Respuesta.** <dos a cinco oraciones, de usted, que contesten la pregunta con lo que dice el texto.>

**Fundamento.**
- <como_citar de cada disposición>, vigente desde <fecha>, <decreto y fecha del DOF>: <lo que dispone, en una línea>.

**Criterios de los tribunales.** (sólo si se pidieron o cambian la respuesta)
- <como_citar del precedente>: <qué sostiene>. <Jurisprudencia o tesis aislada; a quién obliga; vigente o no>.

**Lo que no se pudo verificar.** <citas en ámbar, fuentes que la biblioteca no tiene; o «Nada».>

Consultado en la Biblioteca fiscal de Cumplida el <fecha de hoy>, con la ley vigente al <fecha del hecho>.
Información general; no constituye asesoría fiscal ni legal.
```

## Ejemplo

**Entrada.** «¿Cuánto tiempo tiene el SAT para terminar una visita domiciliaria que empezó en junio de 2026?»

**Lo que hace.** Fecha del hecho: 2026-06-01 (inicio de la visita). `normativa_vigente`
`{"consulta":"plazo para concluir una visita domiciliaria","fecha":"2026-06-01"}` → `CFF:46-A`. `leer_disposicion`
`{"referencia":"CFF 46-A","fecha":"2026-06-01"}` → texto vigente desde el 2022-01-01. Redacta con el plazo general y
los casos de excepción tal como los dice el texto leído, y lo pasa por `verificar_citas`.

**Salida** (con el texto que devolvió la biblioteca el 2026-12-01):

> **Respuesta.** La autoridad debe concluir la visita «dentro de un plazo máximo de doce meses contado a partir de que
> se notifique a los contribuyentes el inicio de las facultades de comprobación». El mismo artículo da plazos distintos
> a ciertos contribuyentes (por ejemplo, los que integran el sistema financiero) y prevé casos en que el plazo se
> suspende; si alguno puede aplicar a su caso, dígamelo y lo reviso en el texto.
>
> **Fundamento.** Artículo 46-A del Código Fiscal de la Federación, en su texto vigente desde el 1 de enero de 2022
> (publicado el 12 de noviembre de 2021 en el Diario Oficial de la Federación): plazo para concluir visitas
> domiciliarias y revisiones de gabinete.
>
> **Lo que no se pudo verificar.** Nada.
>
> Consultado en la Biblioteca fiscal de Cumplida el 1 de diciembre de 2026, con la ley vigente al 1 de junio de 2026.
> Información general; no constituye asesoría fiscal ni legal.

## Límites

- **No es asesoría.** Diga qué dispone la ley y de dónde sale; la decisión sobre el caso es del contador o del abogado.
- **Cite la fuente y la fecha** de cada afirmación legal. Sin una disposición leída en la biblioteca, no concluya:
  diga que no la encontró.
- **No cite de memoria** artículos, párrafos, tesis ni registros, aunque los recuerde. Tampoco funde una respuesta en
  una búsqueda de internet.
- La biblioteca tiene límites de uso (20 llamadas por minuto y 400 al día por conexión). Si responde 429, dígalo y
  espere; no complete con memoria.
- Si la pregunta es sobre datos de un contribuyente (sus CFDI, sus declaraciones), esta skill no los tiene.
