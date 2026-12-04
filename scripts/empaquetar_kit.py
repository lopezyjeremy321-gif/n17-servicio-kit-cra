"""Empaqueta la versión «premium» del kit para descarga: el kit abierto de PP14 (carpeta hermana ../pp14-kit-cra) más las
plantillas extendidas de negocio/kit-premium/. Salida: dist/kit-cra-premium-<fecha>.zip (fuera de git: se vende, no se
publica). Uso: python scripts/empaquetar_kit.py"""
from __future__ import annotations

import zipfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PP14 = ROOT.parent / "pp14-kit-cra"
DEL_KIT = ["kitcra/__init__.py", "kitcra/plazos.py", "kitcra/securitytxt.py", "kitcra/gestion.py", "kitcra/herramientas.py",
           "plantillas/POLITICA-CVD.en.md", "plantillas/POLITICA-CVD.es.md", "plantillas/reporte/ALERTA-TEMPRANA-24H.md",
           "plantillas/reporte/NOTIFICACION-72H.md", "plantillas/reporte/INFORME-FINAL.md", "docs/ci/release-cra.yml",
           "docs/RUNBOOK-REPORTE.md", "docs/RUNBOOK-REPORTING.en.md", "web/plazos.js", "LICENSE"]


def _src(f: str) -> Path:
    """Origen de cada archivo. PP14 movió su workflow de docs/ci/ a .github/workflows/ (commit 0ab1f7f); en el zip sigue en docs/ci/."""
    p = PP14 / f
    if not p.exists() and f == "docs/ci/release-cra.yml":
        p = PP14 / ".github" / "workflows" / "release-cra.yml"
    return p


def empaquetar() -> Path:
    faltan = [f for f in DEL_KIT if not _src(f).exists()]
    if faltan:
        raise SystemExit(f"Falta pp14-kit-cra al lado o estos archivos: {faltan}")
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    salida = dist / f"kit-cra-premium-{date.today():%Y%m%d}.zip"
    with zipfile.ZipFile(salida, "w", zipfile.ZIP_DEFLATED) as z:
        for f in DEL_KIT:
            z.write(_src(f), f"kit-cra/{f}")
        for f in sorted((ROOT / "negocio" / "kit-premium").iterdir()):
            z.write(f, f"kit-cra/premium/{f.name}")
        z.writestr("kit-cra/LEAME.txt", "CRA Readiness Kit. Start with premium/GUIA-PASO-A-PASO.md. "
                   "Preparation material, not legal advice. Contact: jeremy@jeiperdservices.com\n")
    return salida


if __name__ == "__main__":
    p = empaquetar()
    with zipfile.ZipFile(p) as z:
        print(p, len(z.namelist()), "archivos")
