---
name: contar-un-plazo-fiscal
description: Cuenta un plazo fiscal en días hábiles (requerimiento, recurso, declaración) con los días inhábiles del SAT, y cita la disposición que lo fija y la regla de conteo.
license: MIT
compatibility: Usa contar_plazo y es_dia_habil de herramientas-fiscales-mcp (servidor MCP local) y el conector https://mcp.cumplida.com/mcp para leer la disposición que fija el plazo.
metadata:
  author: Cumplida
  version: "0.1.0"
  repositorio: https://github.com/Cumplida/skills-fiscales-mx
---

# Contar un plazo fiscal

Use esta skill cuando la persona pregunte cuándo vence un plazo fiscal federal: «me notificaron un requerimiento el
martes, ¿cuándo vence?», «¿hasta cuándo tengo para el recurso de revocación?», «el 17 cae en sábado, ¿cuándo pago?»,
«¿el 2 de abril es hábil para el SAT?».

## Lo que necesita

- Las herramientas **`contar_plazo`** y **`es_dia_habil`** de
  [herramientas-fiscales-mcp](https://github.com/Cumplida/herramientas-fiscales-mcp). Sin ellas no cuente a mano: los
  días inhábiles y las vacaciones del SAT cambian cada año. Diga que falta conectarlas.
- El conector de la **Biblioteca fiscal de Cumplida** (`https://mcp.cumplida.com/mcp`) para leer la disposición que
  fija el plazo.

## Procedimiento

1. **Identifique el plazo y su disposición.** ¿Qué trámite es y qué artículo o regla da el plazo? Si la persona no lo
   sabe, búsquelo: `normativa_vigente` (`{"consulta":"plazo para interponer el recurso de revocación","fecha":"<fecha de notificación>"}`)
   y léalo con `leer_disposicion`. Del texto saque **cuántos días** y **si son hábiles, naturales o meses**. No ponga un
   número de días de memoria.
2. **Fije desde cuándo corre:**
   - Desde una **notificación**: dé la fecha en que se notificó; la herramienta aplica que surte efectos el día hábil
     siguiente y cuenta desde el hábil siguiente a ése. Si la notificación fue por **buzón tributario** o por estrados,
     la fecha en que se tiene por hecha sigue reglas propias del CFF: léalas en la biblioteca antes de contar y diga qué
     fecha usó.
   - Hasta una **fecha fija** (el día 17, una fecha que da la ley): si cae en inhábil, se corre al siguiente hábil.
   - Por **meses**: mismo día del mes de calendario que corresponda.
3. **Elija el modo:** `declaracion` para presentar declaraciones o pagar contribuciones (las vacaciones generales del SAT
   cuentan como hábiles); `tramite` para todo lo demás.
4. **Cuente** con `contar_plazo`:
   - `{"tipo":"desde_notificacion","desde":"2026-03-26","dias":30}`
   - `{"tipo":"dias_habiles","desde":"2026-07-15","dias":5}`
   - `{"tipo":"fecha_limite","desde":"2026-01-17","modo":"declaracion","pago_en_banco":false}`
   - `{"tipo":"meses","desde":"2026-01-31","meses":1}`
   Si la persona sabe de días inhábiles que no están en los datos (una autoridad local, un acuerdo), páselos en
   `dias_inhabiles_adicionales`.
5. **Entregue** con el formato de abajo. Copie los días no contados del `procedimiento` de la herramienta y su
   `fundamento`, más la disposición del paso 1. Si hubo citas legales en su redacción, pase el texto por
   `verificar_citas` de la biblioteca.

## Formato de la respuesta

```
**Vence:** <día de la semana, fecha completa>.

**Cómo se contó.** <de qué fecha y por qué; cuántos días; modo.> No se contaron: <días entre semana con su motivo; y
cuántos sábados y domingos.>

**Fundamento.**
- <disposición que fija el plazo, con su vigencia y DOF, leída en la biblioteca>.
- CFF, artículo 12 (días que no se cuentan; prórroga al siguiente hábil) y, si aplica, artículo 135 (cuándo surte
  efectos una notificación).
- RMF, regla 2.1.6 (días inhábiles y vacaciones del SAT del año).

**Avisos.** <los de la herramienta: años sin datos, días aún no publicados; o «Ninguno».>

Contado con dias-habiles-fiscales <versión> (herramientas-fiscales-mcp) el <fecha de hoy>. Información general; no
constituye asesoría fiscal ni legal.
```

## Ejemplo

**Entrada.** «Me notificaron una resolución el jueves 26 de marzo de 2026. ¿Hasta cuándo tengo para el recurso de
revocación?»

**Lo que hace.** `leer_disposicion` `{"referencia":"CFF 121","fecha":"2026-03-26"}`: el recurso se presenta «dentro
de los treinta días siguientes a aquél en que haya surtido efectos su notificación»; por el artículo 12 del CFF, los
plazos en días se cuentan en días hábiles. Llama `contar_plazo`
`{"tipo":"desde_notificacion","desde":"2026-03-26","dias":30}`.

**Salida** (con la respuesta real de la herramienta):

> **Vence:** jueves 14 de mayo de 2026.
>
> **Cómo se contó.** La notificación del 26 de marzo surtió efectos el 27 de marzo; desde el día hábil siguiente se
> contaron 30 días hábiles, modo trámite. No se contaron: 2 y 3 de abril (días inhábiles del SAT, RMF 2026 regla 2.1.6),
> 1 y 5 de mayo (CFF 12), y 14 sábados y domingos.
>
> **Fundamento.**
> - Artículo 121 del Código Fiscal de la Federación, en su texto vigente desde el 1 de enero de 2022 (DOF del 12 de
>   noviembre de 2021): treinta días siguientes a aquél en que surtió efectos la notificación.
> - CFF, artículo 12 (días que no se cuentan) y artículo 135 (la notificación surte efectos al día hábil siguiente).
> - RMF para 2026, regla 2.1.6 (2 y 3 de abril de 2026, inhábiles para el SAT).
>
> **Avisos.** Ninguno.

## Límites

- **No es asesoría.** Cuenta el plazo con las fechas que le dan; la estrategia es del contador o del abogado.
- **Cite la fuente y la fecha** de la disposición que fija el plazo; sin leerla, no afirme cuántos días son.
- Aplica el artículo 12 del CFF a plazos fiscales federales. Los plazos ante tribunales, los de otras leyes o los de
  autoridades locales pueden contarse distinto: dígalo y no los cuente con esta skill sin revisar su regla.
- No sabe de días inhábiles que el SAT todavía no publica: la herramienta lo avisa; repítalo.
- Recomiende no esperar al último día, sin presentarlo como requisito legal.
