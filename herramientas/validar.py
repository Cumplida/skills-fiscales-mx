#!/usr/bin/env python3
"""Revisa las skills, el plugin, el marketplace y los evals. Sólo biblioteca estándar.

    python3 herramientas/validar.py

Reglas: especificación de Agent Skills (https://agentskills.io/specification) y, para que también se puedan subir a
claude.ai, sólo las claves que acepta (name, description, license, compatibility, metadata, allowed-tools) y la
descripción de hasta 200 caracteres. Sale con 1 si algo falla.
"""

import json
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
CLAVES = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NOMBRE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# Herramientas que las skills pueden nombrar: las del conector de la biblioteca y las de herramientas-fiscales-mcp.
BIBLIOTECA = {"normativa_vigente", "leer_disposicion", "que_cambio_en_la_norma", "que_publico_el_dof", "buscar_jurisprudencia",
              "leer_precedente", "precedentes_de_un_articulo", "vigencia_de_un_criterio", "verificar_citas", "fuentes_y_cobertura"}
LOCALES = {"validar_rfc", "validar_curp", "contar_plazo", "es_dia_habil", "calcular_recargos_y_actualizacion", "leer_cfdi",
           "consultar_69b", "calcular_isr_sueldo", "calcular_aguinaldo", "calcular_finiquito", "tarifa_o_indicador"}
PROHIBIDO = [r"!", r"[\U0001F300-\U0001FAFF]", r"\bIA\b", r"próximamente"]

errores = []


def falla(msg):
    errores.append(msg)


def frontmatter(texto, ruta):
    if not texto.startswith("---\n"):
        falla(f"{ruta}: el frontmatter debe empezar en la primera línea")
        return {}, texto
    fin = texto.index("\n---\n", 4)
    bloque, cuerpo = texto[4:fin], texto[fin + 5:]
    datos, clave = {}, None
    for linea in bloque.splitlines():
        if not linea.strip():
            continue
        if linea.startswith("  ") and clave == "metadata":
            k, _, v = linea.strip().partition(":")
            datos["metadata"][k.strip()] = v.strip().strip('"')
            continue
        k, _, v = linea.partition(":")
        clave = k.strip()
        datos[clave] = {} if clave == "metadata" and not v.strip() else v.strip()
    return datos, cuerpo


def revisar_skill(carpeta):
    ruta = carpeta / "SKILL.md"
    if not ruta.exists():
        falla(f"{carpeta}: falta SKILL.md")
        return None
    texto = ruta.read_text(encoding="utf-8")
    datos, cuerpo = frontmatter(texto, ruta)
    nombre = datos.get("name", "")
    sobran = set(datos) - CLAVES
    if sobran:
        falla(f"{ruta}: claves que claude.ai no acepta: {', '.join(sorted(sobran))}")
    if not NOMBRE.fullmatch(nombre) or len(nombre) > 64:
        falla(f"{ruta}: name inválido «{nombre}»")
    if nombre != carpeta.name:
        falla(f"{ruta}: name «{nombre}» no es el nombre de la carpeta «{carpeta.name}»")
    desc = datos.get("description", "")
    if not desc or len(desc) > 200:
        falla(f"{ruta}: description vacía o de más de 200 caracteres ({len(desc)})")
    if len(datos.get("compatibility", "")) > 500:
        falla(f"{ruta}: compatibility de más de 500 caracteres")
    if not isinstance(datos.get("metadata"), dict):
        falla(f"{ruta}: metadata debe ser un mapa")
    if len(texto.splitlines()) > 500:
        falla(f"{ruta}: más de 500 líneas")
    for seccion in ["## Lo que necesita", "## Procedimiento", "## Formato de la respuesta", "## Ejemplo", "## Límites"]:
        if seccion not in cuerpo:
            falla(f"{ruta}: falta la sección «{seccion}»")
    if "No es asesoría" not in cuerpo or "Cite la fuente y la fecha" not in cuerpo:
        falla(f"{ruta}: los límites deben decir «No es asesoría» y «Cite la fuente y la fecha»")
    for patron in PROHIBIDO:
        prosa = re.sub(r"```.*?```|`[^`]*`", "", cuerpo, flags=re.S)
        if re.search(patron, prosa):
            falla(f"{ruta}: contiene «{patron}» (voz de la marca: sin exclamaciones, emojis ni «IA»)")
    nombradas = set(re.findall(r"`([a-z_0-9]+)`", cuerpo))
    conocidas = BIBLIOTECA | LOCALES
    for n in nombradas:
        if "_" in n and n not in conocidas and n not in {"plazo_octavo_parrafo", "dias_inhabiles_adicionales", "incluir_69", "fecha_de_corte_69b", "fecha_del_hecho", "version_id", "como_citar", "vigente_desde", "solo_obligatoria", "pago_en_banco"}:
            falla(f"{ruta}: nombra `{n}`, que no es una herramienta abierta conocida ni un campo de sus respuestas")
    return nombre


def main():
    skills = sorted(p for p in (RAIZ / "skills").iterdir() if p.is_dir())
    nombres = [revisar_skill(p) for p in skills]
    plugin = json.loads((RAIZ / ".claude-plugin/plugin.json").read_text())
    mercado = json.loads((RAIZ / ".claude-plugin/marketplace.json").read_text())
    mcp = json.loads((RAIZ / ".mcp.json").read_text())
    if [p["name"] for p in mercado["plugins"]] != [plugin["name"]]:
        falla("marketplace.json: el plugin debe llamarse como en plugin.json")
    if set(mcp["mcpServers"]) != {"cumplida-biblioteca", "herramientas-fiscales"}:
        falla(".mcp.json: deben estar la biblioteca y herramientas-fiscales")
    if mcp["mcpServers"]["cumplida-biblioteca"].get("url") != "https://mcp.cumplida.com/mcp":
        falla(".mcp.json: URL de la biblioteca")
    version = plugin["version"]
    for n in nombres:
        if not n:
            continue
        ev = RAIZ / "evals" / f"{n}.json"
        if not ev.exists():
            falla(f"evals: falta {ev.name}")
            continue
        e = json.loads(ev.read_text())
        if e.get("skill") != n or not 2 <= len(e.get("casos", [])) <= 5:
            falla(f"{ev.name}: skill distinta o fuera de 2 a 5 casos")
        for c in e.get("casos", []):
            if not c.get("id") or not c.get("entrada") or not c.get("debe"):
                falla(f"{ev.name}: caso sin id, entrada o debe")
        meta = frontmatter((RAIZ / "skills" / n / "SKILL.md").read_text(), n)[0].get("metadata", {})
        if meta.get("version") != version:
            falla(f"{n}: metadata.version ({meta.get('version')}) distinta de plugin.json ({version})")
    if not re.search(rf"## \[{re.escape(version)}\]", (RAIZ / "CHANGELOG.md").read_text()):
        falla(f"CHANGELOG.md: falta la versión {version}")
    if errores:
        print("\n".join(errores))
        sys.exit(1)
    print(f"{len(nombres)} skills, plugin {plugin['name']} {version}, marketplace {mercado['name']} y evals: bien.")


if __name__ == "__main__":
    main()
