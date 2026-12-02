"""Pruebas de N17: herramienta «¿le aplica?» (Python = JS con node y reglas), contraste, paquete del kit, palabras
prohibidas, correos privados y que nada promete cumplimiento."""
import itertools
import json
import re
import shutil
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path

from cra.aplica import evaluar

ROOT = Path(__file__).resolve().parent.parent


def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PARES = {"texto": ("#1a1422", "#f6f4f8"), "apagado": ("#4d4459", "#ffffff"), "apagado fondo": ("#4d4459", "#f6f4f8"), "enlace": ("#5b2a86", "#f6f4f8"), "enlace tarjeta": ("#5b2a86", "#ffffff"),
         "ok": ("#24693a", "#ffffff"), "aviso": ("#7a5200", "#ffffff"), "no": ("#9a3412", "#ffffff"), "botón main": ("#ffffff", "#5b2a86"), "cabecera tabla": ("#1a1422", "#ebe6f0"),
         "héroe": ("#f5f0fa", "#22142e"), "héroe apagado": ("#d3c8de", "#22142e"), "registro": ("#c8f06a", "#22142e"), "celda": ("#f5f0fa", "#2e1d3d"), "botón": ("#22142e", "#c8f06a"),
         "oscuro texto": ("#f1ecf6", "#120c18"), "oscuro tarjeta": ("#f1ecf6", "#1b1324"), "oscuro apagado": ("#cbc0d6", "#1b1324"), "oscuro enlace": ("#cfa8f5", "#120c18"),
         "oscuro enlace tarjeta": ("#cfa8f5", "#1b1324"), "oscuro ok": ("#9be3ad", "#1b1324"), "oscuro aviso": ("#f3cf73", "#1b1324"), "oscuro no": ("#ffb08a", "#1b1324"),
         "oscuro botón main": ("#1b1324", "#cfa8f5"), "oscuro cabecera tabla": ("#f1ecf6", "#251a31"), "oscuro héroe": ("#d3c8de", "#170d20")}
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed)\b", re.I)
PRIVADOS = ("luisfeliz073", "lopezyjeremy321@gmail")
HOY = "2026-12-02"


class Contraste(unittest.TestCase):
    def test_tokens(self):
        malos = {k: round(ratio(a, b), 2) for k, (a, b) in PARES.items() if ratio(a, b) < 4.5}
        self.assertFalse(malos, malos)


class Aplica(unittest.TestCase):
    def casos(self):
        bools = (True, False)
        for m, t, c, s, e, sb, ct, pr in itertools.product(bools, ("software", "dispositivo", "saas_producto", "saas_solo"), bools,
                                                            ("ninguno", "sanitario"), bools, bools, bools, bools):
            yield [m, t, c, s, e, sb, ct, pr, sb or e, 1 if pr else 4, HOY]
        yield [True, "software", True, "ninguno", True, False, False, False, False, 0, "2026-09-11"]
        yield [True, "dispositivo", True, "marino", True, True, True, True, True, 99, "2027-12-11"]

    def test_js_igual_que_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node no instalado")
        casos = list(self.casos())
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "casos.json"
            f.write_text(json.dumps(casos), encoding="utf-8")
            js = (f"const N=require({json.dumps(str(ROOT / 'web' / 'aplica.js'))});const c=require({json.dumps(str(f))});"
                  "console.log(JSON.stringify(c.map(a=>N.evaluar(...a))))")
            out = json.loads(subprocess.run([node, "-e", js], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(len(out), len(casos))
        self.assertEqual(out, [evaluar(*c) for c in casos])

    def test_reglas(self):
        r = evaluar(True, "dispositivo", True, "ninguno", True, False, False, False, False, 1, HOY)
        self.assertEqual(r["veredicto"], "probable")
        self.assertEqual(r["prioridades"][0], "reporte_ya")                  # ya vende: el reporte rige desde sep 2026
        self.assertEqual(r["oferta"], "proyecto")                             # sin CI ni SBOM
        self.assertEqual((r["dias_reporte"], r["dias_general"]), (82, 374))
        self.assertEqual(evaluar(False, "software", True, "ninguno", True, True, True, True, True, 1, HOY)["veredicto"], "probablemente_no")
        self.assertEqual(evaluar(True, "saas_solo", True, "ninguno", True, True, True, True, True, 1, HOY)["veredicto"], "abogado")
        self.assertEqual(evaluar(True, "software", False, "ninguno", True, True, True, True, True, 1, HOY)["veredicto"], "abogado")
        self.assertEqual(evaluar(True, "software", True, "sanitario", True, True, True, True, True, 1, HOY)["veredicto"], "abogado")
        nuevo = evaluar(True, "software", True, "ninguno", False, True, True, False, True, 1, HOY)
        self.assertNotIn("reporte_ya", nuevo["prioridades"])
        self.assertIn("reporte_antes_de_lanzar", nuevo["prioridades"])
        self.assertEqual(nuevo["oferta"], "kit")
        self.assertIn("tratamiento_remoto", evaluar(True, "saas_producto", True, "ninguno", True, True, True, True, True, 1, HOY)["motivos"])

    def test_textos_para_cada_salida(self):
        texto = (ROOT / "scripts" / "build_site.py").read_text(encoding="utf-8")
        for clave in ("reporte_ya", "contacto_cvd", "sbom", "ci", "reporte_antes_de_lanzar", "clasificacion_abogado", "soporte_y_documentacion", "consulta_abogado",
                      "sin_mercado_ue", "sector_excluido", "saas_independiente", "codigo_abierto_no_comercial", "producto_digital_ue", "tratamiento_remoto",
                      "probable", "probablemente_no", "abogado", "kit", "proyecto", "ninguna"):
            self.assertGreaterEqual(texto.count(f'"{clave}":'), 2, clave)              # EN y ES


class Paquete(unittest.TestCase):
    def test_zip(self):
        if not (ROOT.parent / "pp14-kit-cra" / "kitcra" / "plazos.py").exists():
            self.skipTest("pp14 no está al lado")
        from scripts.empaquetar_kit import empaquetar
        with zipfile.ZipFile(empaquetar()) as z:
            n = z.namelist()
        self.assertIn("kit-cra/kitcra/plazos.py", n)
        self.assertIn("kit-cra/premium/GUIA-PASO-A-PASO.md", n)
        self.assertFalse([x for x in n if x.endswith(".key")])


class Textos(unittest.TestCase):
    def archivos(self):
        for base in ("negocio", "web", "scripts", "cra"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".html", ".css"):
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())

    def test_sin_palabras_prohibidas(self):
        malos = [(p.name, m.group(0)) for p in self.archivos() for m in PROHIBIDAS.finditer(p.read_text(encoding="utf-8"))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            for x in PRIVADOS:
                self.assertNotIn(x, t, p.name)

    def test_no_promete_cumplimiento(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            self.assertNotRegex(t, r"hace cumplir|makes you compliant|ensures compliance|garantiza el cumplimiento|100 ?% compliant", p.name)


if __name__ == "__main__":
    unittest.main()
