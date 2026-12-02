"""Verificación de N17: axe (WCAG 2.2 AA + buenas prácticas) en EN, ES y el artículo, claro y oscuro; móvil 390 px sin
scroll horizontal; la herramienta «¿le aplica?» usada de verdad en tres perfiles y comparada con cra/aplica.py; calendario de
la cabecera; documentos servidos. Salida: verificacion/resultados.json. Uso: python scripts/verify_site.py (puerto 4642)"""
import functools
import json
import re
import subprocess
import sys
import threading
from datetime import date
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from cra.aplica import evaluar  # noqa: E402

TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
PAGINAS = ("/cra-readiness/", "/es/cra/", "/blog/cra-reporting-24-72-hours/")
PUERTO = 4642
PERFILES = {  # nombre: (respuestas en el formulario, argumentos para evaluar())
    "dispositivo_en_mercado_sin_nada": ({"mercado": "si", "tipo": "dispositivo", "comercial": "si", "sector": "ninguno", "en_mercado": "si", "sbom": "no", "contacto": "no", "proceso": "no", "ci": "no", "productos": "2"},
                                        (True, "dispositivo", True, "ninguno", True, False, False, False, False, 2)),
    "saas_independiente": ({"mercado": "si", "tipo": "saas_solo", "comercial": "si", "sector": "ninguno", "en_mercado": "si", "sbom": "no", "contacto": "si", "proceso": "no", "ci": "si", "productos": "1"},
                           (True, "saas_solo", True, "ninguno", True, False, True, False, True, 1)),
    "app_nueva_con_ci": ({"mercado": "si", "tipo": "software", "comercial": "si", "sector": "ninguno", "en_mercado": "no", "sbom": "si", "contacto": "no", "proceso": "no", "ci": "si", "productos": "1"},
                         (True, "software", True, "ninguno", False, True, False, False, True, 1)),
}


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)


def main():
    s = ThreadingHTTPServer(("127.0.0.1", PUERTO), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{PUERTO}"
    out, errores, axe = {"axe": {}}, [], Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    tx = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            for path in PAGINAS:
                pg.goto(base + path)
                pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto(base + PAGINAS[1])
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            if scheme == "light":
                pg.goto(base + PAGINAS[0])
                pg.screenshot(path=str(ROOT / "web" / "og.png"), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
            ctx.close()
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errores.append(str(e)))
        pg.on("console", lambda m: errores.append(m.text) if m.type == "error" else None)
        usos = {}
        for lang, path in (("es", PAGINAS[1]), ("en", PAGINAS[0])):
            pg.goto(base + path)
            tx[lang] = json.loads(pg.inner_text("#datos-aplica"))
            hoy = pg.evaluate("new Date().toISOString().slice(0,10)")
            for nombre, (resp, args) in PERFILES.items():
                for k, v in resp.items():
                    if k == "productos":
                        pg.fill("#f-productos", v)
                    else:
                        pg.select_option(f"#f-{k}", v)
                pagina = {"veredicto": pg.inner_text("#r-veredicto"), "prioridades": pg.locator("#r-prioridades li").all_inner_texts(), "oferta": pg.inner_text("#r-oferta")}
                esperado = evaluar(*args, hoy)
                usos[f"{lang} {nombre}"] = {"pagina": pagina, "python": esperado,
                                            "igual": pagina["veredicto"] == tx[lang]["veredicto"][esperado["veredicto"]]
                                            and pagina["prioridades"] == [tx[lang]["prioridades"][x] for x in esperado["prioridades"]]
                                            and pagina["oferta"] == tx[lang]["oferta"][esperado["oferta"]]}
                if lang == "es" and nombre == "dispositivo_en_mercado_sin_nada":
                    pg.locator("#tool").scroll_into_view_if_needed()
                    pg.screenshot(path=str(shots / "herramienta.png"))
        cal = {"svg": pg.locator(".hallmark svg.cal").count(), "hitos": pg.locator(".hitos li").count()}
        archivos = {}
        for f in ("/docs/CONTRATO.md", "/docs/CREEM-PRODUCTO.md", "/docs/kit-premium/GUIA-PASO-A-PASO.md", "/docs/kit-premium/REGISTRO-VULNERABILIDADES.csv"):
            r = pg.request.get(base + f)
            archivos[f] = r.status == 200 and len(r.body()) > 200
        pg.goto(base + PAGINAS[2])
        articulo = {"titulo": pg.inner_text("h1"), "secciones": pg.locator("main h2").count(), "enlace_pp14": pg.locator('a[href^="https://pp14-kit-cra"]').count()}
        ctx.close()
        m = b.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")
        pg = m.new_page()
        for path in PAGINAS:
            pg.goto(base + path)
            out[f"movil_sin_scroll_horizontal {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(base + PAGINAS[1])
        pg.screenshot(path=str(shots / "movil-oscuro.png"))
        b.close()
    s.shutdown()
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    pruebas = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"], cwd=ROOT, capture_output=True, text=True)
    n = re.search(r"Ran (\d+) tests", pruebas.stderr)
    res = {"fecha": date.today().isoformat(), "herramienta": usos, "calendario": cal, "articulo": articulo, "archivos": archivos, "axe": out["axe"],
           "axe_violaciones_total": out["axe_total"], "paginas_x_modos": len(out["axe"]), "errores_js": errores,
           "movil_sin_scroll_horizontal": all(v for k, v in out.items() if k.startswith("movil_")),
           "pruebas": {"ejecutadas": int(n.group(1)) if n else 0, "ok": pruebas.returncode == 0, "saltadas": pruebas.stderr.count("skipped")}}
    res["criterios"] = {
        "herramienta_igual_que_python_en_6_usos": len(usos) == 6 and all(u["igual"] for u in usos.values()),
        "perfil_en_mercado_prioriza_reporte": usos["es dispositivo_en_mercado_sin_nada"]["python"]["prioridades"][0] == "reporte_ya",
        "saas_independiente_manda_a_abogado": usos["es saas_independiente"]["python"]["veredicto"] == "abogado",
        "calendario_en_cabecera": cal == {"svg": 1, "hitos": 3},
        "articulo_en_con_enlace_a_pp14": articulo["enlace_pp14"] >= 1 and articulo["secciones"] >= 4,
        "documentos_servidos": all(archivos.values()),
        "axe_0": out["axe_total"] == 0, "movil_ok": res["movil_sin_scroll_horizontal"], "sin_errores_js": not errores, "pruebas_ok": res["pruebas"]["ok"],
    }
    (ROOT / "verificacion").mkdir(exist_ok=True)
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res["criterios"], ensure_ascii=False, indent=1))
    print(json.dumps(out["axe"], ensure_ascii=False))
    print({k: v["pagina"] for k, v in list(usos.items())[:1]})


if __name__ == "__main__":
    main()
