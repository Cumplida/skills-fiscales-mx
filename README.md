<!-- cumplida:cabecera -->
<p align="center">
  <a href="https://cumplida.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset=".github/marca/logo-oscuro.svg">
      <img src=".github/marca/logo-claro.svg" alt="Cumplida" width="176">
    </picture>
  </a>
</p>

<h1 align="center">skills-fiscales-mx</h1>

<p align="center">Skills para Claude: consulta de ley fiscal con la versión vigente a la fecha del hecho, explicar un CFDI, contar un plazo fiscal y revisar proveedores en el 69-B.</p>

<p align="center">
  <a href="https://github.com/Cumplida/skills-fiscales-mx/actions/workflows/ci.yml"><img alt="Pruebas" src="https://img.shields.io/github/actions/workflow/status/Cumplida/skills-fiscales-mx/ci.yml?branch=main&label=pruebas&style=flat-square&labelColor=67645c&color=1a2b4a"></a>
  <a href="https://github.com/Cumplida/skills-fiscales-mx/blob/main/LICENSE"><img alt="Licencia" src="https://img.shields.io/badge/licencia-MIT-1a2b4a?style=flat-square&labelColor=67645c"></a>
  <a href="https://github.com/Cumplida/skills-fiscales-mx/blob/main/CHANGELOG.md"><img alt="Versión" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FCumplida%2Fskills-fiscales-mx%2Fmain%2F.claude-plugin%2Fplugin.json&query=%24.version&label=versi%C3%B3n&style=flat-square&labelColor=67645c&color=1a2b4a"></a>
  <a href="https://agentskills.io/specification"><img alt="Formato" src="https://img.shields.io/badge/formato-Agent%20Skills-1a2b4a?style=flat-square&labelColor=67645c"></a>
</p>

<p align="center">
  <a href="#instalación">Instalación</a> ·
  <a href="#cómo-trabajan">Cómo trabajan</a> ·
  <a href="#límites">Límites</a> ·
  <a href="https://github.com/Cumplida/herramientas-fiscales-mcp">herramientas-fiscales-mcp</a>
</p>
<!-- /cumplida:cabecera -->

## Para qué sirve y para quién

Cuatro skills para Claude que le enseñan a trabajar preguntas fiscales de México como lo haría un contador cuidadoso:
con la ley vigente a la fecha del hecho, con la cuenta hecha por una herramienta y no de memoria, citando la fuente y
diciendo lo que no se puede concluir. Son para contadores, fiscalistas y despachos que usan Claude (en Claude Code, en la
aplicación de escritorio o en claude.ai).

Usan sólo lo abierto: el conector remoto de la [Biblioteca fiscal de Cumplida](https://github.com/Cumplida/biblioteca-fiscal-mcp)
(`https://mcp.cumplida.com/mcp`, sin cuenta) para la ley, y el servidor local
[herramientas-fiscales-mcp](https://github.com/Cumplida/herramientas-fiscales-mcp) para las cuentas.

| Skill | Cuándo se usa | Qué usa |
| --- | --- | --- |
| [`consulta-fiscal-mx`](skills/consulta-fiscal-mx/SKILL.md) | «¿Qué dice la ley sobre…?», «¿desde cuándo aplica…?», «¿sigue vigente esta tesis?» | Biblioteca: `normativa_vigente`, `leer_disposicion`, `que_cambio_en_la_norma`, `buscar_jurisprudencia`, `leer_precedente`, `verificar_citas` |
| [`explicar-un-cfdi`](skills/explicar-un-cfdi/SKILL.md) | «Explícame este XML», «¿por qué me retuvieron?», «¿a qué factura corresponde este pago?» | `leer_cfdi` |
| [`contar-un-plazo-fiscal`](skills/contar-un-plazo-fiscal/SKILL.md) | «Me notificaron el martes, ¿cuándo vence?», «el 17 cae en sábado» | `contar_plazo`, `es_dia_habil` y la biblioteca para la disposición que fija el plazo |
| [`revisar-proveedores-69b`](skills/revisar-proveedores-69b/SKILL.md) | «¿Alguno de mis proveedores está en el 69-B?» | `consultar_69b`, `validar_rfc` y la biblioteca para el artículo 69-B |

## Uso en cinco líneas

En Claude Code 2.1.275 o posterior:

```text
/plugin install fiscal-mx --marketplace Cumplida/skills-fiscales-mx
```

Después pregunte, por ejemplo: «Me notificaron una resolución el 26 de marzo de 2026, ¿hasta cuándo tengo para el
recurso de revocación?». El plugin trae las cuatro skills y conecta los dos servidores.

### Instalación

#### Claude Code, como plugin (recomendado)

Este repositorio es a la vez un *marketplace* de Claude Code (`.claude-plugin/marketplace.json`, nombre `cumplida`) y
el plugin `fiscal-mx` que lista. El plugin trae las skills y, en su `.mcp.json`, los dos servidores: la biblioteca
(remota) y herramientas-fiscales-mcp (local, con `npx`; requiere [Node.js](https://nodejs.org/) 20 o posterior).

```text
/plugin install fiscal-mx --marketplace Cumplida/skills-fiscales-mx
```

O en dos pasos, en cualquier versión con plugins, desde la sesión o desde la terminal:

```text
/plugin marketplace add Cumplida/skills-fiscales-mx
/plugin install fiscal-mx@cumplida
```

```bash
claude plugin marketplace add Cumplida/skills-fiscales-mx
claude plugin install fiscal-mx@cumplida
```

Las skills quedan como `/fiscal-mx:consulta-fiscal-mx`, `/fiscal-mx:explicar-un-cfdi`,
`/fiscal-mx:contar-un-plazo-fiscal` y `/fiscal-mx:revisar-proveedores-69b`, y Claude las usa solo cuando la pregunta
corresponde. `/mcp` muestra los dos servidores. Guías oficiales:
[Create a marketplace](https://code.claude.com/docs/en/plugin-marketplaces) y
[Skills](https://code.claude.com/docs/en/skills).

#### Claude Code, sólo las skills

Copie las carpetas de [`skills/`](skills/) a `~/.claude/skills/` (todos sus proyectos) o a `.claude/skills/` de un
proyecto, y conecte los servidores aparte:

```bash
claude mcp add --transport http cumplida-biblioteca https://mcp.cumplida.com/mcp
claude mcp add --transport stdio herramientas-fiscales -- npx -y github:Cumplida/herramientas-fiscales-mcp#v0.1.0
```

#### claude.ai y la aplicación de escritorio

1. Descargue el ZIP de cada skill de [`paquetes/`](paquetes/) (cada uno trae la carpeta de la skill en su raíz).
2. En **Customize › Skills**, **+**, **+ Create skill**, **Upload a skill**, y suba el ZIP. Las skills necesitan la
   ejecución de código activada (**Settings › Capabilities**, *Create and edit files*; en Team y Enterprise lo activa
   quien administra la organización).
3. Agregue la biblioteca como conector: **Customize › Connectors**, **+ Add › Add custom connector**, URL
   `https://mcp.cumplida.com/mcp`, sin inicio de sesión
   ([instrucciones](https://github.com/Cumplida/biblioteca-fiscal-mcp#claude-claudeai-y-la-aplicación-de-escritorio)).

En claude.ai no se puede conectar un servidor local, así que `explicar-un-cfdi`, `contar-un-plazo-fiscal` y
`revisar-proveedores-69b` dirán que les falta herramientas-fiscales-mcp y no harán la cuenta de memoria. En la
aplicación de escritorio, agréguelo en `claude_desktop_config.json`
([instrucciones](https://github.com/Cumplida/herramientas-fiscales-mcp#claude-desktop)).
Guía oficial: [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

#### Otros asistentes

Las skills siguen el formato abierto [Agent Skills](https://agentskills.io/specification): una carpeta con `SKILL.md`
y su frontmatter. Un asistente que lea ese formato y se conecte a los dos servidores MCP puede usarlas; cómo se
instalan depende de cada uno.

## Consulta en línea

La ley, en [cumplida.com/biblioteca](https://cumplida.com/biblioteca); las calculadoras, en
[cumplida.com/herramientas](https://cumplida.com/herramientas); los conectores, en
[cumplida.com/conectores](https://cumplida.com/conectores).

## Cómo trabajan

Las cuatro siguen las mismas reglas:

1. **La ley, de la biblioteca y a la fecha del hecho.** Ninguna cita de memoria: `normativa_vigente` y
   `leer_disposicion` con la fecha que importa, y `verificar_citas` antes de entregar un texto con citas.
2. **Las cuentas, de una herramienta.** Plazos, montos y cruces salen de herramientas-fiscales-mcp, con su
   procedimiento. Si la herramienta no está, lo dicen.
3. **Cada respuesta con su fuente y su fecha**, separando lo que dice el texto de su lectura.
4. **Lo que no se puede concluir, se dice.** Por ejemplo, que aparecer en el 69-B no prueba que la operación de su
   cliente fuera inexistente.
5. De usted, en llano, sin exclamaciones, y con el aviso de que no es asesoría.

Cada `SKILL.md` trae su procedimiento, el formato de la respuesta, un ejemplo de entrada y salida y sus límites.

## Evaluación

[`evals/`](evals/) trae de dos a tres casos por skill: la pregunta, lo que la respuesta **debe** hacer (las llamadas, la
cifra, la cita) y lo que **no debe**. Están escritos para revisarse a mano o con un arnés de evaluación; **no se han
corrido**. Las fechas y cifras esperadas salen de las pruebas de cada librería y de respuestas reales de la biblioteca.

## Fundamento legal

Las skills no fijan el fundamento: lo leen en la biblioteca a la fecha del hecho. Los ejemplos citan textos leídos el 1
de diciembre de 2026: artículos 12, 46-A, 69-B, 121 y 135 del Código Fiscal de la Federación (texto vigente desde el 1
de enero de 2022, DOF del 12 de noviembre de 2021) y la regla 2.1.6 de la Resolución Miscelánea Fiscal para 2026.

## Límites

- **No es asesoría fiscal ni legal.** Dicen qué dispone la ley, hacen la cuenta y señalan qué revisar; la decisión es
  del contador o del abogado.
- **Cite la fuente y la fecha:** las skills lo piden en cada respuesta; una respuesta sin ellas no sigue la skill.
- **Dependen de los dos servidores.** Sin la biblioteca no contestan de ley; sin herramientas-fiscales-mcp no hacen
  cuentas ni cruces.
- **No tienen datos de ningún contribuyente:** trabajan con lo que la persona pega (un XML, una lista de RFC, una
  fecha). Para la cartera de un despacho existe el conector del despacho de Cumplida, con la cuenta de cada persona.
- La biblioteca tiene límites de uso (20 llamadas por minuto y 400 al día por conexión).
- Que Claude elija una skill depende de su descripción y de la pregunta; si no la usa, pídala por su nombre.

## Cómo citar

> Cumplida (2026). *skills-fiscales-mx: skills para Claude sobre ley fiscal mexicana* (versión 0.1.0).
> https://github.com/Cumplida/skills-fiscales-mx

También en [`CITATION.cff`](CITATION.cff).

## Desarrollo

```sh
python3 herramientas/validar.py           # frontmatter, nombres, secciones, voz, plugin, marketplace y evals
python3 herramientas/empaquetar.py        # arma paquetes/<skill>.zip para claude.ai
claude plugin validate .                  # si tiene Claude Code: valida el plugin
claude plugin validate .claude-plugin/marketplace.json
```

Una skill se cambia en su `SKILL.md` y, después, se corre `empaquetar.py`; el CI falla si un ZIP no corresponde a su
carpeta. Una versión nueva sube `version` en `plugin.json` y en `metadata.version` de cada skill, y se anota en el
`CHANGELOG.md`.

Cómo contribuir: [`CONTRIBUTING.md`](CONTRIBUTING.md). Soporte: [`SUPPORT.md`](SUPPORT.md). Seguridad:
[`SECURITY.md`](SECURITY.md).

## English summary

Four Agent Skills for Claude on Mexican tax law: answering a legal question with the version of the law in force on
the date of the facts (with citations checked before delivery), explaining a CFDI e-invoice, counting a tax deadline in
business days, and cross-checking suppliers against the SAT's 69-B list without over-concluding. They rely only on open
pieces: Cumplida's remote tax library connector (`https://mcp.cumplida.com/mcp`) and the local
`herramientas-fiscales-mcp` server. Install as a Claude Code plugin (`/plugin install fiscal-mx --marketplace
Cumplida/skills-fiscales-mx`) or upload the ZIPs in `paquetes/` to claude.ai. Written in Spanish. Not tax advice. MIT
license. Made by [Cumplida](https://cumplida.com).

<!-- cumplida:pie -->
---

## Sobre Cumplida

Cumplida es software de auditoría y cumplimiento fiscal para despachos contables de México. Con la e.firma de cada cliente descarga del SAT sus CFDI y declaraciones y los concilia todos los días para decirle al despacho qué falta, qué no cuadra y qué riesgo tiene.

[cumplida.com](https://cumplida.com) · [Biblioteca fiscal](https://cumplida.com/biblioteca) · [Conectores de Cumplida](https://cumplida.com/conectores) · [Todas las herramientas abiertas](https://github.com/Cumplida) · [hola@cumplida.com](mailto:hola@cumplida.com)

### Otras herramientas abiertas de Cumplida

| Repositorio | Qué hace | Para quién |
| --- | --- | --- |
| [biblioteca-fiscal-mcp](https://github.com/Cumplida/biblioteca-fiscal-mcp) | Ley fiscal y jurisprudencia de México por MCP, vigentes a una fecha y listas para citar. Sin cuenta, sólo lectura. | Asistentes de inteligencia artificial |
| [rfc-mx](https://github.com/Cumplida/rfc-mx) | Valida RFC y CURP con su dígito verificador y explica por qué no son válidos. JavaScript, Python y línea de comandos. | Contadores y fiscalistas · Quienes programan |
| [dias-habiles-fiscales](https://github.com/Cumplida/dias-habiles-fiscales) | Cuenta plazos fiscales en días hábiles conforme al artículo 12 del CFF, con los días inhábiles del SAT. JavaScript y Python. | Contadores y fiscalistas · Quienes programan |
| [recargos-y-actualizacion](https://github.com/Cumplida/recargos-y-actualizacion) | Calcula la actualización y los recargos de una contribución (CFF 17-A y 21) con el INPC y las tasas oficiales. JavaScript y Python. | Contadores y fiscalistas · Quienes programan |
| [calculadoras-de-nomina-mx](https://github.com/Cumplida/calculadoras-de-nomina-mx) | Calculadoras de nómina en línea y biblioteca de JavaScript y Python: ISR de sueldos con subsidio, aguinaldo, prima vacacional, PTU, finiquito y liquidación, y cuotas del IMSS e INFONAVIT. | Contadores y fiscalistas · Quienes programan |
| [datos-fiscales-mx](https://github.com/Cumplida/datos-fiscales-mx) | Datos fiscales de fuente oficial en JSON, CSV y Excel: tarifas del ISR y del RESICO, UMA, salarios mínimos, INPC, recargos, cuotas del IMSS y el calendario fiscal 2027. | Contadores y fiscalistas · Quienes programan |
| [herramientas-fiscales-mcp](https://github.com/Cumplida/herramientas-fiscales-mcp) | Servidor MCP local para su asistente de inteligencia artificial: valida RFC y CURP, cuenta plazos en días hábiles, calcula recargos, lee CFDI, cruza el 69-B y calcula ISR de sueldos, aguinaldo y finiquito, con su fundamento. | Asistentes de inteligencia artificial |
| [listas-69b-mx](https://github.com/Cumplida/listas-69b-mx) | Las listas de los artículos 69 y 69-B del CFF publicadas por el SAT, normalizadas y con historial. | Contadores y fiscalistas · Quienes programan |
| [cfdi-lector](https://github.com/Cumplida/cfdi-lector) | Lee CFDI 4.0 y 3.3 (ingreso, egreso, traslado, pago y nómina) con sus complementos y los entrega como datos. JavaScript, Python y línea de comandos. | Quienes programan |
| [xml-a-excel](https://github.com/Cumplida/xml-a-excel) | Convierte los XML de sus CFDI, sueltos o en ZIP, a un Excel con comprobantes, conceptos, pagos, nómina y resumen por mes. En su navegador, sin subir nada. | Contadores y fiscalistas |
| [plantillas-fiscales-mx](https://github.com/Cumplida/plantillas-fiscales-mx) | Plantillas de Excel y formatos de Word para contadores: control de cartera, recargos, plazos en días hábiles, IVA mensual, ISR de sueldos y validación de RFC, sin macros y con su fundamento. | Contadores y fiscalistas |

<sub>© 2026 Cumplida · Zapopan, Jalisco, México · Licencia de este repositorio: [MIT](LICENSE) · No constituye asesoría fiscal ni legal.</sub>
<!-- /cumplida:pie -->
