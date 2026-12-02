"""«¿Le aplica el CRA y qué le toca primero?» Lógica única de la herramienta de N17; web/aplica.js la repite y
tests/test_n17.py compara ambas con node. Resultado ORIENTATIVO, no legal: la decisión final requiere un abogado.

Base (páginas oficiales abiertas el 2 dic 2026):
- Ámbito: productos con elementos digitales comercializados en la UE, incluido su tratamiento remoto de datos; el SaaS
  independiente no es, por sí mismo, un producto con elementos digitales (FAQ de la Comisión, sección 1).
- Exclusiones del art. 2: productos sanitarios (2017/745, 2017/746), vehículos de motor (2019/2144), aviación civil
  (Reglamento 2018/1139), equipos marinos (2014/90/UE) (FAQ, 1.9).
- Código abierto publicado sin actividad comercial: fuera, en general (resumen de la Comisión).
- Reporte (art. 14) desde el 11 sep 2026, también para productos ya en el mercado (art. 69.3); el resto, 11 dic 2027.
"""
from __future__ import annotations

from datetime import date

REPORTE = date(2026, 9, 11)
GENERAL = date(2027, 12, 11)
SECTORES_EXCLUIDOS = ("sanitario", "automocion", "aviacion", "marino")
TIPOS = ("software", "dispositivo", "saas_producto", "saas_solo")


def evaluar(mercado_ue: bool, tipo: str, comercial: bool, sector: str, en_mercado: bool, sbom: bool, contacto: bool,
            proceso_reporte: bool, ci: bool, productos: int, hoy: str) -> dict:
    """Devuelve {'veredicto', 'motivos', 'prioridades', 'dias_reporte', 'dias_general', 'oferta'}.
    veredicto: 'probable' | 'probablemente_no' | 'abogado' (dudoso: revisar con abogado)."""
    h = date.fromisoformat(hoy)
    n = max(1, min(50, int(productos or 1)))
    motivos: list[str] = []
    if not mercado_ue:
        veredicto = "probablemente_no"
        motivos.append("sin_mercado_ue")
    elif sector in SECTORES_EXCLUIDOS:
        veredicto = "abogado"
        motivos.append("sector_excluido")
    elif tipo == "saas_solo":
        veredicto = "abogado"
        motivos.append("saas_independiente")
    elif not comercial:
        veredicto = "abogado"
        motivos.append("codigo_abierto_no_comercial")
    else:
        veredicto = "probable"
        motivos.append("producto_digital_ue")
        if tipo == "saas_producto":
            motivos.append("tratamiento_remoto")

    prioridades: list[str] = []
    if veredicto == "probable":
        if en_mercado and not proceso_reporte:
            prioridades.append("reporte_ya")          # rige desde el 11 sep 2026, también para lo ya vendido
        if not contacto:
            prioridades.append("contacto_cvd")
        if not sbom:
            prioridades.append("sbom")
        if not ci:
            prioridades.append("ci")
        if not en_mercado and not proceso_reporte:
            prioridades.append("reporte_antes_de_lanzar")
        prioridades += ["clasificacion_abogado", "soporte_y_documentacion"]
    elif veredicto == "abogado":
        prioridades.append("consulta_abogado")
        if mercado_ue and not contacto:
            prioridades.append("contacto_cvd")       # buena práctica aunque no aplique
    else:
        if not contacto:
            prioridades.append("contacto_cvd")

    if veredicto != "probable":
        oferta = "ninguna" if veredicto == "probablemente_no" and contacto else "kit"
    elif n >= 3 or (not ci and not sbom):
        oferta = "proyecto"
    else:
        oferta = "kit"
    return {"veredicto": veredicto, "motivos": motivos, "prioridades": prioridades,
            "dias_reporte": (h - REPORTE).days, "dias_general": (GENERAL - h).days, "oferta": oferta}
