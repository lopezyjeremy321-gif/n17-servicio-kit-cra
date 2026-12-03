"""Genera site/: /cra-readiness/ (EN, también en /), /es/cra/ (ES, también en /es/) y el artículo
/blog/cra-reporting-24-72-hours/. Cabecera «calendario CRA» con la posición real de hoy entre la entrada en vigor y la
aplicación general, la herramienta «¿le aplica y qué le toca primero?» (web/aplica.js = cra/aplica.py), plazos, qué cubre el
kit y qué requiere abogado, oferta, prueba (resultados reales de PP14) y documentos. Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from cra.aplica import GENERAL, REPORTE  # noqa: E402

SITE = ROOT / "site"
URL = "https://n17-servicio-kit-cra.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n17-servicio-kit-cra"
PP14 = "https://pp14-kit-cra.vercel.app"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
BLOG = "/blog/cra-reporting-24-72-hours/"
E = html.escape
HOY = date.today()
VIGOR = date(2024, 12, 10)
PP14_RES = ROOT.parent / "pp14-kit-cra" / "verificacion" / "resultados.json"
DOCS = [("CONTRATO.md", "Project contract (draft)", "Contrato del proyecto (borrador)"), ("CREEM-PRODUCTO.md", "Digital kit product page (draft)", "Ficha del kit digital (borrador)"),
        ("kit-premium/GUIA-PASO-A-PASO.md", "Kit: step-by-step guide", "Kit: guía paso a paso"), ("kit-premium/AVISO-SEGURIDAD.md", "Kit: security advisory template", "Kit: plantilla de aviso de seguridad"),
        ("kit-premium/PERIODO-SOPORTE.md", "Kit: support period statement", "Kit: declaración de periodo de soporte"), ("kit-premium/REGISTRO-VULNERABILIDADES.csv", "Kit: vulnerability register (CSV)", "Kit: registro de vulnerabilidades (CSV)")]

T = {
    "en": {"path": "/cra-readiness/", "other": "/es/cra/", "ol": "Español", "title": "Cyber Resilience Act readiness for small software and IoT manufacturers",
           "desc": "Does the EU Cyber Resilience Act apply to your product, and what comes first? A free orientation tool, a US$199–499 kit and fixed-price implementation: signed SBOMs, scanning, CVD, security.txt and a 24/72-hour reporting drill. Not legal advice.",
           "skip": "Skip to content", "tag": "N17 · CRA readiness", "reg": "Regulation (EU) 2024/2847",
           "h1": "CRA reporting is already live. The rest is preparation.",
           "hero": "Since 11 September 2026, manufacturers selling in the EU must report actively exploited vulnerabilities within 24 and 72 hours, also for products already on the market. Everything else applies from 11 December 2027. I help small software and IoT teams that work in English or Spanish get ready, calmly, release by release.",
           "cta": "Does it apply to you?", "cta2": "Book 15 minutes",
           "cal_h": "Where we are", "hoy": "As of", "hitos": [("10 Dec 2024", "in force"), ("11 Sep 2026", "reporting"), ("11 Dec 2027", "everything else")],
           "cal_txt": "Reporting has applied for {r} days · {g} days until general application",
           "tool_h": "Does the CRA apply, and what comes first?", "tool_p": "Ten quick answers. The result is an orientation, not legal advice: scope and classification need a lawyer. Calculated in your browser; the button only opens an email with your answers.",
           "f": {"mercado": "Do you sell or make the product available in the EU?", "tipo": "What is it?", "comercial": "Is it supplied in a commercial activity (sold, monetised, or with paid support)?",
                 "sector": "Is it covered by one of these sector laws?", "en_mercado": "Is a version already on the market?", "sbom": "Do you produce an SBOM for every release?",
                 "contacto": "Do you have a security contact and a disclosure policy?", "proceso": "Do you have a reporting process (owner, deputy, drafts)?", "ci": "Do you build releases in CI (GitHub Actions, GitLab…)?", "productos": "How many products or firmware lines?"},
           "tipos": [("software", "Software or app you ship"), ("dispositivo", "Connected device with firmware"), ("saas_producto", "Cloud backend that a device or app needs to work"), ("saas_solo", "Standalone SaaS only")],
           "sectores": [("ninguno", "None of these"), ("sanitario", "Medical devices"), ("automocion", "Motor vehicles"), ("aviacion", "Civil aviation under EASA rules"), ("marino", "Marine equipment")],
           "si": "Yes", "no": "No", "out_v": "Orientation", "out_m": "Why", "out_p": "What comes first", "out_o": "Best fit", "btn": "Email me this result",
           "tx": {"veredicto_l": "Orientation", "asunto": "CRA orientation", "dias": "Reporting has applied for {r} days · {g} days until 11 Dec 2027.",
                  "veredicto": {"probable": "The CRA probably applies", "probablemente_no": "Probably outside the CRA", "abogado": "Unclear: check with a lawyer"},
                  "motivos": {"sin_mercado_ue": "The CRA covers products made available on the EU market.", "sector_excluido": "Products under that sector law are excluded by Article 2, but the boundary needs a lawyer.",
                              "saas_independiente": "Standalone SaaS is not itself a product with digital elements, unless it is the remote data processing of one.",
                              "codigo_abierto_no_comercial": "Open source published outside a commercial activity is generally out of scope; stewards have lighter duties.",
                              "producto_digital_ue": "A product with digital elements supplied commercially in the EU.", "tratamiento_remoto": "A backend a product needs to work counts as its remote data processing."},
                  "prioridades": {"reporte_ya": "Reporting process now: it already applies to products on the market (owner, deputy, 24/72 h drafts, a drill).",
                                  "contacto_cvd": "A front door: security.txt and a coordinated disclosure policy.", "sbom": "A signed SBOM for every release, so you know which versions are affected.",
                                  "ci": "Move releases into CI so SBOM, scan and signing happen automatically.", "reporte_antes_de_lanzar": "Have the reporting process ready before the first EU release.",
                                  "clasificacion_abogado": "With a lawyer: classification (default, important, critical) before Dec 2027.",
                                  "soporte_y_documentacion": "Support period, risk assessment and technical documentation for Dec 2027.",
                                  "consulta_abogado": "Ask a lawyer whether and how the CRA applies to your case."},
                  "oferta": {"kit": "The kit (US$199–499): templates and workflows you set up yourself.", "proyecto": "The implementation project (from US$2,000): I set it up in your CI and run a drill.", "ninguna": "Nothing to buy: you already have the basics."}},
           "dates_h": "Deadlines", "th": ["Date", "What applies", "Source"],
           "dates": [("11 Sep 2026", "Report actively exploited vulnerabilities and severe incidents: early warning 24 h, notification 72 h, final report 14 days after a fix (vulnerability) or one month after the notification (incident). Also for products already on the market."),
                     ("11 Dec 2027", "Essential requirements, vulnerability handling, technical documentation, conformity assessment, CE marking.")],
           "cover_h": "What the kit covers, and what needs a lawyer", "kit_h": "The kit and I cover", "law_h": "You and a lawyer decide",
           "kit": ["Signed SBOM (CycloneDX + SPDX) on every release", "Vulnerability scan and register, VEX", "Coordinated disclosure policy and security.txt", "24/72-hour reporting runbook, drafts and a drill", "Secure distribution: signed artifacts"],
           "law": ["Whether the CRA applies to your product", "Classification: default, important (Annex III) or critical (Annex IV)", "Risk assessment and support period", "Conformity assessment, EU declaration, CE marking"],
           "offer_h": "Offer", "plans": [("Kit · Starter", "US$199", ["GitHub Actions workflow: SBOM, scan, keyless signing", "security.txt generator and validator", "CVD policy EN + ES", "Reporting runbook and drafts", "Step-by-step guide"]),
                                          ("Kit · Team", "US$499", ["Everything in Starter", "Advisory, support-period and register templates", "Recorded drill walkthrough", "One 30-minute review call"]),
                                          ("Implementation", "from US$2,000", ["Set up in your CI by pull request", "Your security.txt and CVD policy live", "A reporting drill with your team", "Register and VEX started", "US$2,000–6,000 by number of products"])],
           "offer_n": "Opening prices, to be validated with the first clients. Only for teams that work in English or Spanish.",
           "proof_h": "Proof: the open kit, tested", "proof_l": "See the PP14 case study",
           "lim_h": "What I don't do", "lim": ["Legal advice, product classification or conformity assessment", "Say that your product complies", "Send anything to ENISA or a CSIRT on your behalf", "Work in German or French"],
           "docs_h": "Documents", "blog_l": "Article: CRA reporting in 24/72 hours for a 5-person dev team",
           "faq_h": "Questions", "faq": [("We are a 4-person team. Is this really for us?", "Yes: the CRA has no size exemption for reporting. According to the Commission summary, micro and small enterprises cannot be fined for missing the 24-hour early warning, but the other deadlines apply."),
                                        ("We only make a SaaS.", "Standalone SaaS is generally not a product with digital elements. If your cloud is the backend a device or app needs, it can be in scope as remote data processing. Check with a lawyer."),
                                        ("Do you need access to our code?", "For the project, read access to the repository and the right to open pull requests. No production access, ever.")],
           "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)", "volver": "Back to CRA readiness"},
    "es": {"path": "/es/cra/", "other": "/cra-readiness/", "ol": "English", "title": "Preparación para el Reglamento de Ciberresiliencia (CRA) para pequeños fabricantes de software e IoT",
           "desc": "¿Le aplica el Reglamento de Ciberresiliencia y qué le toca primero? Herramienta orientativa gratuita, kit de US$199–499 e implantación a precio fijo: SBOM firmados, escaneo, CVD, security.txt y simulacro de reporte 24/72 h. No es asesoría legal.",
           "skip": "Saltar al contenido", "tag": "N17 · Preparación CRA", "reg": "Reglamento (UE) 2024/2847",
           "h1": "El reporte del CRA ya rige. Lo demás es preparación.",
           "hero": "Desde el 11 de septiembre de 2026, quien vende en la UE debe reportar en 24 y 72 horas las vulnerabilidades explotadas activamente, también de productos ya vendidos. Todo lo demás aplica desde el 11 de diciembre de 2027. Ayudo a equipos pequeños de software e IoT que trabajan en español o inglés a prepararse con calma, versión a versión.",
           "cta": "¿Le aplica?", "cta2": "Agenda 15 minutos",
           "cal_h": "Dónde estamos", "hoy": "A fecha de", "hitos": [("10 dic 2024", "en vigor"), ("11 sep 2026", "reporte"), ("11 dic 2027", "todo lo demás")],
           "cal_txt": "El reporte aplica desde hace {r} días · faltan {g} días para la aplicación general",
           "tool_h": "¿Le aplica el CRA y qué le toca primero?", "tool_p": "Diez respuestas rápidas. El resultado es orientativo, no asesoría legal: el ámbito y la clasificación requieren un abogado. Se calcula en su navegador; el botón solo abre un correo con sus respuestas.",
           "f": {"mercado": "¿Vende o pone el producto a disposición en la UE?", "tipo": "¿Qué es?", "comercial": "¿Se suministra en una actividad comercial (venta, monetización o soporte de pago)?",
                 "sector": "¿Lo cubre alguna de estas leyes sectoriales?", "en_mercado": "¿Hay ya una versión en el mercado?", "sbom": "¿Genera un SBOM en cada versión?",
                 "contacto": "¿Tiene contacto de seguridad y política de divulgación?", "proceso": "¿Tiene proceso de reporte (responsable, suplente, borradores)?", "ci": "¿Publica las versiones desde CI (GitHub Actions, GitLab…)?", "productos": "¿Cuántos productos o líneas de firmware?"},
           "tipos": [("software", "Software o app que distribuye"), ("dispositivo", "Dispositivo conectado con firmware"), ("saas_producto", "Nube que un dispositivo o app necesita para funcionar"), ("saas_solo", "Solo un SaaS independiente")],
           "sectores": [("ninguno", "Ninguna"), ("sanitario", "Productos sanitarios"), ("automocion", "Vehículos de motor"), ("aviacion", "Aviación civil bajo normas de EASA"), ("marino", "Equipos marinos")],
           "si": "Sí", "no": "No", "out_v": "Orientación", "out_m": "Por qué", "out_p": "Qué le toca primero", "out_o": "Lo que mejor encaja", "btn": "Enviarme este resultado",
           "tx": {"veredicto_l": "Orientación", "asunto": "Orientación CRA", "dias": "El reporte aplica desde hace {r} días · faltan {g} días para el 11 dic 2027.",
                  "veredicto": {"probable": "Probablemente le aplica el CRA", "probablemente_no": "Probablemente fuera del CRA", "abogado": "Dudoso: consúltelo con un abogado"},
                  "motivos": {"sin_mercado_ue": "El CRA cubre productos comercializados en el mercado de la UE.", "sector_excluido": "El art. 2 excluye los productos de esa ley sectorial, pero el límite lo debe revisar un abogado.",
                              "saas_independiente": "Un SaaS independiente no es, por sí mismo, un producto con elementos digitales, salvo que sea el tratamiento remoto de datos de uno.",
                              "codigo_abierto_no_comercial": "El código abierto publicado sin actividad comercial queda en general fuera; los administradores tienen obligaciones más ligeras.",
                              "producto_digital_ue": "Producto con elementos digitales suministrado comercialmente en la UE.", "tratamiento_remoto": "Un backend que el producto necesita para funcionar cuenta como su tratamiento remoto de datos."},
                  "prioridades": {"reporte_ya": "Proceso de reporte ya: aplica también a lo que ya vende (responsable, suplente, borradores 24/72 h, un simulacro).",
                                  "contacto_cvd": "Una puerta de entrada: security.txt y política de divulgación coordinada.", "sbom": "Un SBOM firmado en cada versión, para saber qué versiones están afectadas.",
                                  "ci": "Pasar las versiones a CI para que SBOM, escaneo y firma sean automáticos.", "reporte_antes_de_lanzar": "Tener el proceso de reporte listo antes de la primera versión en la UE.",
                                  "clasificacion_abogado": "Con un abogado: clasificación (por defecto, importante, crítico) antes de dic 2027.",
                                  "soporte_y_documentacion": "Periodo de soporte, evaluación de riesgos y documentación técnica para dic 2027.",
                                  "consulta_abogado": "Pregunte a un abogado si el CRA aplica a su caso y cómo."},
                  "oferta": {"kit": "El kit (US$199–499): plantillas y workflows que monta usted.", "proyecto": "El proyecto de implantación (desde US$2.000): lo monto en su CI y hacemos un simulacro.", "ninguna": "Nada que comprar: ya tiene lo básico."}},
           "dates_h": "Plazos", "th": ["Fecha", "Qué aplica", "Fuente"],
           "dates": [("11 sep 2026", "Reportar vulnerabilidades explotadas activamente e incidentes graves: alerta temprana 24 h, notificación 72 h, informe final 14 días después de la corrección (vulnerabilidad) o un mes tras la notificación (incidente). También de productos ya en el mercado."),
                     ("11 dic 2027", "Requisitos esenciales, gestión de vulnerabilidades, documentación técnica, evaluación de conformidad, marcado CE.")],
           "cover_h": "Qué cubre el kit y qué requiere un abogado", "kit_h": "El kit y yo cubrimos", "law_h": "Lo deciden usted y un abogado",
           "kit": ["SBOM firmado (CycloneDX + SPDX) en cada versión", "Escaneo y registro de vulnerabilidades, VEX", "Política de divulgación coordinada y security.txt", "Runbook de reporte 24/72 h, borradores y simulacro", "Distribución segura: artefactos firmados"],
           "law": ["Si el CRA aplica a su producto", "Clasificación: por defecto, importante (anexo III) o crítico (anexo IV)", "Evaluación de riesgos y periodo de soporte", "Evaluación de conformidad, declaración UE, marcado CE"],
           "offer_h": "Oferta", "plans": [("Kit · Inicial", "US$199", ["Workflow de GitHub Actions: SBOM, escaneo, firma sin claves", "Generador y validador de security.txt", "Política CVD EN + ES", "Runbook y borradores de reporte", "Guía paso a paso"]),
                                           ("Kit · Equipo", "US$499", ["Todo lo del Inicial", "Plantillas de aviso, periodo de soporte y registro", "Simulacro grabado paso a paso", "Una llamada de revisión de 30 minutos"]),
                                           ("Implantación", "desde US$2.000", ["Montado en su CI por pull request", "Su security.txt y su política CVD publicados", "Simulacro de reporte con su equipo", "Registro y VEX iniciados", "US$2.000–6.000 según nº de productos"])],
           "offer_n": "Precios de apertura, a validar con los primeros clientes. Solo para equipos que trabajan en español o inglés.",
           "proof_h": "Prueba: el kit abierto, probado", "proof_l": "Vea el caso PP14",
           "lim_h": "Lo que no hago", "lim": ["Asesoría legal, clasificación del producto ni evaluación de conformidad", "Decir que su producto cumple la ley", "Enviar nada a ENISA ni a un CSIRT en su nombre", "Trabajar en alemán o francés"],
           "docs_h": "Documentos", "blog_l": "Artículo (en inglés): CRA reporting in 24/72 hours for a 5-person dev team",
           "faq_h": "Preguntas", "faq": [("Somos 4 personas. ¿De verdad es para nosotros?", "Sí: el reporte no tiene exención por tamaño. Según el resumen de la Comisión, a micro y pequeñas empresas no se les puede multar por no cumplir la alerta temprana de 24 h, pero el resto de plazos sí aplica."),
                                         ("Solo tenemos un SaaS.", "Un SaaS independiente en general no es un producto con elementos digitales. Si su nube es el backend que necesita un dispositivo o una app, puede entrar como tratamiento remoto de datos. Consúltelo con un abogado."),
                                         ("¿Necesita acceso a nuestro código?", "Para el proyecto, lectura del repositorio y permiso para abrir pull requests. Nunca acceso a producción.")],
           "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)", "volver": "Volver a preparación CRA"},
}
FUENTE_REP = "https://digital-strategy.ec.europa.eu/en/policies/cra-reporting"
FUENTE_RES = "https://digital-strategy.ec.europa.eu/en/policies/cra-summary"
FAQ = "https://ec.europa.eu/newsroom/dae/redirection/document/122331"


def head(lang, title, desc, path):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{URL}{path}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{URL}/og.png">
<meta name="theme-color" content="#22142e"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">"""


def calendario(t) -> str:
    total = (GENERAL - VIGOR).days
    x = lambda d: 20 + 960 * (d - VIGOR).days / total
    xr, xh = x(REPORTE), x(min(max(HOY, VIGOR), GENERAL))
    marcas = "".join(f'<g><line x1="{x(d):.1f}" y1="34" x2="{x(d):.1f}" y2="66" class="tick"/></g>' for d in (VIGOR, REPORTE, GENERAL))
    svg = f"""<svg class="cal" viewBox="0 0 1000 80" role="img" aria-labelledby="cal-t"><title id="cal-t">{E(t['cal_txt'].format(r=(HOY - REPORTE).days, g=(GENERAL - HOY).days))}</title>
<rect x="20" y="44" width="960" height="12" rx="6" class="pista"/><rect x="{xr:.1f}" y="44" width="{max(0, xh - xr):.1f}" height="12" class="vigente"/>
<rect x="20" y="44" width="{xr - 20:.1f}" height="12" rx="6" class="pasado"/>{marcas}
<circle cx="{xh:.1f}" cy="50" r="11" class="hoy"/></svg>"""
    hitos = "".join(f"<li><b>{E(a)}</b><span>{E(b)}</span></li>" for a, b in t["hitos"])
    return f"""<h2 class="cal-h">{t['cal_h']}</h2>{svg}<ol class="hitos">{hitos}</ol>
<p class="cal-txt"><span class="punto" aria-hidden="true"></span> {t['hoy']}: {HOY.isoformat()} · {E(t['cal_txt'].format(r=(HOY - REPORTE).days, g=(GENERAL - HOY).days))}</p>"""


def herramienta(t) -> str:
    sino = lambda n, defecto="si": (f'<select id="f-{n}" name="{n}" data-etiqueta="{E(t["f"][n])}"><option value="si"{" selected" if defecto == "si" else ""}>{t["si"]}</option>'
                                    f'<option value="no"{" selected" if defecto == "no" else ""}>{t["no"]}</option></select>')
    opc = lambda n, ops: f'<select id="f-{n}" name="{n}" data-etiqueta="{E(t["f"][n])}">' + "".join(f'<option value="{v}">{E(l)}</option>' for v, l in ops) + "</select>"
    campos = [("mercado", sino("mercado")), ("tipo", opc("tipo", t["tipos"])), ("comercial", sino("comercial")), ("sector", opc("sector", t["sectores"])),
              ("en_mercado", sino("en_mercado")), ("sbom", sino("sbom", "no")), ("contacto", sino("contacto", "no")), ("proceso", sino("proceso", "no")), ("ci", sino("ci")),
              ("productos", f'<input id="f-productos" name="productos" type="number" min="1" max="50" value="1" inputmode="numeric" data-etiqueta="{E(t["f"]["productos"])}">')]
    form = "".join(f'<div class="campo"><label for="f-{n}">{E(t["f"][n])}</label>{w}</div>' for n, w in campos)
    return f"""<div class="tool"><form id="aplica" class="form-tool">{form}<button class="cta" type="submit">{t['btn']}</button></form>
<div class="tool-out" aria-live="polite"><p class="out-l">{t['out_v']}</p><p id="r-veredicto" class="veredicto">—</p><p class="out-l">{t['out_m']}</p><p id="r-motivos"></p>
<p class="out-l">{t['out_p']}</p><ol id="r-prioridades" class="prio"></ol><p class="out-l">{t['out_o']}</p><p id="r-oferta"></p><p id="r-dias" class="dias"></p></div></div>
<script type="application/json" id="datos-aplica">{json.dumps(t['tx'], ensure_ascii=False).replace("</", "<\\/")}</script>"""


def prueba(lang) -> str:
    es = lang == "es"
    if not PP14_RES.exists():
        return ""
    r = json.loads(PP14_RES.read_text(encoding="utf-8"))
    p = r["pipeline"]
    s = p["sembrada"]["principal"]
    pl = p["simulacro"]["plazos"]
    items = ([f"3 versiones del producto demo, {p['releases'][0]['componentes']} componentes cada una, SBOM CycloneDX y SPDX firmados: 6/6 firmas verifican y un SBOM alterado no verifica.",
              f"La dependencia sembrada ({s['paquete']} {s['version']}, {s['alias'][0]}, {s['gravedad']}) se detectó solo en la v1.1.0 y desapareció en la v1.2.0.",
              f"Consulta al catálogo CISA KEV: no figura. El simulacro supuso pruebas de explotación y generó los 3 borradores: alerta {pl['alerta_temprana'][:10]}, notificación {pl['notificacion'][:10]}, informe final {pl['informe_final'][:10]}.",
              f"Criterios de verificación cumplidos: {sum(r['criterios'].values())}/{len(r['criterios'])}."]
             if es else
             [f"3 releases of the demo product, {p['releases'][0]['componentes']} components each, signed CycloneDX and SPDX SBOMs: 6/6 signatures verify and a tampered SBOM does not.",
              f"The seeded dependency ({s['paquete']} {s['version']}, {s['alias'][0]}, {s['gravedad']}) was found only in v1.1.0 and gone in v1.2.0.",
              f"Checked against CISA KEV: not listed. The drill assumed evidence of exploitation and produced the 3 drafts: early warning {pl['alerta_temprana'][:10]}, notification {pl['notificacion'][:10]}, final report {pl['informe_final'][:10]}.",
              f"Verification criteria met: {sum(r['criterios'].values())}/{len(r['criterios'])}."])
    return "<ul class=\"prueba\">" + "".join(f"<li>{E(x)}</li>" for x in items) + "</ul>"


def page(lang: str) -> str:
    t, es = T[lang], lang == "es"
    otro = "en" if es else "es"
    planes = "".join(f'<div class="plan"><h3>{E(n)}</h3><p class="precio">{E(pr)}</p><ul>{"".join(f"<li>{E(x)}</li>" for x in inc)}</ul></div>' for n, pr, inc in t["plans"])
    fechas = "".join(f'<tr><th scope="row">{E(d)}</th><td>{E(q)}</td><td><a href="{FUENTE_REP if i == 0 else FUENTE_RES}">{"Comisión Europea" if es else "European Commission"}</a> · <a href="{FAQ}">FAQ</a></td></tr>' for i, (d, q) in enumerate(t["dates"]))
    docs = "".join(f'<li><a href="/docs/{f}">{E(es_n if es else en_n)}</a></li>' for f, en_n, es_n in DOCS)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}}
    return head(lang, t["title"], t["desc"], t["path"]) + f"""<link rel="alternate" hreflang="en" href="{URL}/cra-readiness/"><link rel="alternate" hreflang="es" href="{URL}/es/cra/">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t['skip']}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t['tag']}</span><a href="{t['other']}" hreflang="{otro}" lang="{otro}">{t['ol']}</a></div>
<div class="hero"><p class="registro">{t['reg']}</p><h1>{E(t['h1'])}</h1><p class="sub">{E(t['hero'])}</p>
<p class="acciones"><a class="cta" href="#tool">{t['cta']}</a><a class="cta sec" href="{CAL}">{t['cta2']}</a></p>{calendario(t)}</div></header>
<main id="main" class="wrap">
<section id="tool" aria-labelledby="h-tool"><h2 id="h-tool">{t['tool_h']}</h2><p class="lead">{E(t['tool_p'])}</p>{herramienta(t)}</section>
<section aria-labelledby="h-dates"><h2 id="h-dates">{t['dates_h']}</h2><div class="tabla"><table><thead><tr>{''.join(f'<th scope="col">{h}</th>' for h in t['th'])}</tr></thead><tbody>{fechas}</tbody></table></div></section>
<section aria-labelledby="h-cover"><h2 id="h-cover">{t['cover_h']}</h2><div class="dos"><div class="caja si-caja"><h3>{t['kit_h']}</h3><ul>{''.join(f'<li>{E(x)}</li>' for x in t['kit'])}</ul></div>
<div class="caja abogado"><h3>{t['law_h']}</h3><ul>{''.join(f'<li>{E(x)}</li>' for x in t['law'])}</ul></div></div></section>
<section aria-labelledby="h-offer"><h2 id="h-offer">{t['offer_h']}</h2><div class="planes">{planes}</div><p>{E(t['offer_n'])}</p></section>
<section aria-labelledby="h-proof"><h2 id="h-proof">{t['proof_h']}</h2>{prueba(lang)}<p><a class="cta" href="{PP14}{'/es/kit-cra/' if es else '/cra-kit/'}">{t['proof_l']}</a> <a href="{BLOG}">{t['blog_l']}</a></p></section>
<section aria-labelledby="h-lim"><h2 id="h-lim">{t['lim_h']}</h2><ul class="no">{''.join(f'<li>{E(x)}</li>' for x in t['lim'])}</ul></section>
<section aria-labelledby="h-docs"><h2 id="h-docs">{t['docs_h']}</h2><ul>{docs}</ul></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t['faq_h']}</h2>{faq}</section>
<section id="contacto" aria-labelledby="h-c"><h2 id="h-c">{'Contacto' if es else 'Contact'}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t['cta2']}</a></p></section>
</main><footer class="wrap"><p>{t['foot']} · <a href="{REPO}">GitHub</a></p></footer><script src="/aplica.js"></script></body></html>"""


def md(texto: str) -> str:
    def linea(s):
        s = E(s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
        return re.sub(r"(https?://[^\s)<]+?)([.,;]?)(?=[\s)]|$)", r'<a href="\1">\1</a>\2', s)
    out = []
    for b in texto.strip().split("\n\n"):
        b = b.strip()
        ls = b.split("\n")
        if b.startswith("# "):
            out.append(f"<h1>{linea(b[2:])}</h1>")
        elif b.startswith("## "):
            out.append(f"<h2>{linea(b[3:])}</h2>")
        elif all(re.match(r"^(- |\d+\. |   )", l) for l in ls):
            tag = "ol" if ls[0][0].isdigit() else "ul"
            items, cur = [], ""
            for l in ls:
                if re.match(r"^(- |\d+\. )", l):
                    if cur:
                        items.append(cur)
                    cur = re.sub(r"^(- |\d+\. )", "", l)
                else:
                    cur += " " + l.strip()
            items.append(cur)
            out.append(f"<{tag}>" + "".join(f"<li>{linea(x)}</li>" for x in items) + f"</{tag}>")
        else:
            out.append(f"<p>{linea(' '.join(ls))}</p>")
    return "\n".join(out)


def articulo() -> str:
    texto = (ROOT / "negocio" / "ARTICULO-EN.md").read_text(encoding="utf-8")
    titulo = texto.split("\n", 1)[0].lstrip("# ").strip()
    return head("en", titulo, "How a small dev team can meet the CRA 24-hour and 72-hour reporting deadlines: process, a tested drill and limits.", BLOG) + f"""</head><body><a class="skip" href="#main">Skip to content</a>
<main id="main" class="wrap articulo">{md(texto)}<p><a href="/cra-readiness/">{T['en']['volver']}</a> · <a href="/es/cra/">{T['es']['volver']}</a></p></main>
<footer class="wrap"><p>{T['en']['foot']}</p></footer></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("cra-readiness", "es/cra", "docs/kit-premium", BLOG.strip("/")):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "aplica.js", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    if (ROOT / "web" / "og.png").exists():
        shutil.copy(ROOT / "web" / "og.png", SITE / "og.png")
    for f, *_ in DOCS:
        shutil.copy(ROOT / "negocio" / f, SITE / "docs" / f)
    for lang, rutas in (("en", ("", "cra-readiness")), ("es", ("es", "es/cra"))):
        for r in rutas:
            (SITE / r).mkdir(parents=True, exist_ok=True)
            (SITE / r / "index.html").write_text(page(lang), encoding="utf-8")
    (SITE / BLOG.strip("/") / "index.html").write_text(articulo(), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/cra-readiness/", "/es/cra/", BLOG)) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import creem  # enlaces de pago de Creem (negocio/creem-links.json)
    print("enlaces de Creem en", creem.inyectar(ROOT), "páginas")
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
