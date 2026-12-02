---
name: revisar-proveedores-69b
description: Cruza una lista de RFC de proveedores con las listas 69-B y 69 del SAT y explica qué dice la ley según la situación de cada uno, sin concluir más de lo que prueban los datos.
license: MIT
compatibility: Usa consultar_69b (descarga el listado público de github.com/Cumplida/listas-69b-mx) y validar_rfc de herramientas-fiscales-mcp, y el conector https://mcp.cumplida.com/mcp para citar la ley.
metadata:
  author: Cumplida
  version: "0.1.0"
  repositorio: https://github.com/Cumplida/skills-fiscales-mx
---

# Revisar proveedores en las listas 69-B y 69

Use esta skill cuando la persona quiera saber si sus proveedores (o los de un cliente) aparecen en las listas del SAT:
«¿alguno de estos RFC está en el 69-B?», «revisa mis proveedores contra la lista de EFOS», «este proveedor salió como
definitivo, ¿qué hago?».

## Lo que necesita

- La herramienta **`consultar_69b`** de
  [herramientas-fiscales-mcp](https://github.com/Cumplida/herramientas-fiscales-mcp). Es la única que usa la red:
  descarga el listado público normalizado de [listas-69b-mx](https://github.com/Cumplida/listas-69b-mx). Sin ella, no
  conteste de memoria si un RFC está o no está: diga que falta conectarla o remita a la consulta del SAT.
- El conector de la **Biblioteca fiscal de Cumplida** (`https://mcp.cumplida.com/mcp`) para leer los artículos 69-B y
  69 del CFF a la fecha que importa.

## Procedimiento

1. **Reúna los RFC.** De una lista pegada, de un Excel o de los CFDI (con `leer_cfdi`, el RFC del emisor). Quite
   duplicados. Si alguno parece mal escrito, revíselo con `validar_rfc` y dígalo; no lo corrija por su cuenta.
2. **Cruce:** `consultar_69b` con `{"rfcs":["AAA010101AAA", "..."]}`. Agregue `"incluir_69": true` sólo si la persona
   lo pide o si la revisión es amplia (descarga 39 MB más).
3. **Lea la ley a la fecha que importa** con la biblioteca: `leer_disposicion` `{"referencia":"CFF 69-B","fecha":"<hoy o la de la operación>"}`
   y, si hubo coincidencias en el 69, `{"referencia":"CFF 69"}`. Lo que diga de los efectos, tómelo de ese texto.
4. **Explique cada coincidencia según su situación**, con lo que dice el texto leído:
   - **Presunto:** el SAT presume que el proveedor no tuvo capacidad para realizar las operaciones; el proveedor puede
     desvirtuarlo. Todavía no hay listado definitivo.
   - **Definitivo:** el listado definitivo se publicó en el DOF y la ley dice que las operaciones de esos comprobantes
     no producen ni produjeron efecto fiscal; quien les dio efectos tiene un plazo, contado desde esa publicación, para
     acreditar que la operación existió o corregir su situación. La herramienta cuenta ese plazo
     (`plazo_octavo_parrafo`): dé la fecha y diga si ya venció.
   - **Desvirtuado** o **Sentencia favorable:** el proveedor salió de la presunción o la resolución quedó sin efectos.
   - **Listas del 69** (créditos firmes, no localizados, sentencias, etcétera): son otra cosa; no implican presunción
     de operaciones inexistentes. Diga en cuál está y con qué fecha.
5. **Diga lo que los datos no prueban** (vea «Límites») y lo que conviene revisar: los CFDI recibidos de cada proveedor
   en coincidencia, en qué ejercicios, y la documentación que muestra que la operación existió. Para cuantificar los
   CFDI recibidos hace falta otra fuente (la descarga del SAT del contribuyente); esta skill no la tiene.
6. **Verifique** las citas de su texto con `verificar_citas` de la biblioteca antes de entregar.

## Formato de la respuesta

```
**Resultado.** Se revisaron <N> RFC contra el listado del 69-B con corte del SAT al <fecha_de_corte_69b>
(<y las listas del 69 con fecha <…>>). Aparecen <M>; <N−M> no aparecen.

| RFC | Lista y situación | Publicación en el DOF | Plazo del octavo párrafo |
| --- | --- | --- | --- |
| <RFC> | 69-B · Definitivo | <fecha> | vence el <fecha> (<vencido o no>) |

**Qué dice la ley.** <por situación, con el texto leído; cita formal con vigencia y DOF.>

**Lo que esto no prueba.** <viñetas.>

**Qué revisar.** <viñetas.>

Datos: listas-69b-mx (normalización de los archivos del SAT), corte del <fecha>. Consultado el <fecha de hoy>.
Información general; no constituye asesoría fiscal ni legal.
```

## Ejemplo

**Entrada.** «Revisa estos proveedores: EJE010101AB1, PRUE800101AB2, SIN123456ZZ9.» (RFC inventados de los datos de
prueba de listas-69b-mx.)

**Lo que devuelve `consultar_69b`** con el listado de prueba: corte 2026-10-31; EJE010101AB1 aparece como Definitivo
(publicado en el DOF el 2025-09-22) y como Sentencia favorable en un procedimiento anterior; PRUE800101AB2, Presunto;
SIN123456ZZ9 no aparece. Plazo del octavo párrafo de EJE010101AB1: vence el 2025-11-03, ya vencido.

**Salida.**

> **Resultado.** Se revisaron 3 RFC contra el listado del 69-B con corte del SAT al 31 de octubre de 2026. Aparecen 2;
> 1 no aparece.
>
> | RFC | Lista y situación | Publicación en el DOF | Plazo del octavo párrafo |
> | --- | --- | --- | --- |
> | EJE010101AB1 | 69-B · Definitivo (y Sentencia favorable en un procedimiento anterior) | 22 de septiembre de 2025 | venció el 3 de noviembre de 2025 |
> | PRUE800101AB2 | 69-B · Presunto | — | no aplica todavía |
>
> **Qué dice la ley.** <Los párrafos del artículo 69-B que aplican a cada situación, tomados del texto que devolvió la
> biblioteca, con su cita formal.>
>
> **Lo que esto no prueba.** Que las operaciones con EJE010101AB1 hayan sido inexistentes en su caso, ni que las de
> SIN123456ZZ9 sean reales: eso depende de las pruebas de cada operación. La situación pudo cambiar después del corte;
> confírmela en el portal del SAT.
>
> **Qué revisar.** Los CFDI recibidos de EJE010101AB1 y de PRUE800101AB2, por ejercicio, y la documentación que
> respalda cada operación.

## Límites

- **No es asesoría** y **no concluye** que una operación fue inexistente, que un CFDI no es deducible o que procede
  corregir: dice en qué lista y situación aparece cada RFC y qué dispone la ley para esa situación.
- **Cite la fuente y la fecha:** el corte del SAT de los datos y la versión del artículo leída en la biblioteca.
- La situación de un contribuyente puede cambiar después del corte. Antes de actuar, confírmela en el SAT.
- Cruza por RFC, no por nombre. Un RFC mal escrito no coincide: revíselo antes.
- No repita los RFC ni los nombres de la persona fuera de la conversación.
