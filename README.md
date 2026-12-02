# N17 · Servicio y kit de preparación CRA para pequeños fabricantes

Negocio de Jeremy López: preparar a estudios pequeños de software e IoT que venden en la UE (y trabajan en **inglés o
español**) para el Reglamento de Ciberresiliencia (Reglamento (UE) 2024/2847). Prueba técnica: **PP14 kit-cra**
(https://pp14-kit-cra.vercel.app/es/kit-cra/).

Página: https://n17-servicio-kit-cra.vercel.app/es/cra/ · English (principal): https://n17-servicio-kit-cra.vercel.app/cra-readiness/

> Preparación, no asesoría legal. Nada aquí dice que un producto cumpla la ley.

![Página ES](docs/capturas/pagina-claro.png)

## Qué quedó listo
| Pieza | Dónde |
|---|---|
| Página EN `/cra-readiness/` (también `/`) y ES `/es/cra/` con plazos, qué cubre el kit y qué requiere abogado, oferta, prueba y FAQ | `scripts/build_site.py` |
| Cabecera «calendario CRA»: posición real de la fecha de publicación entre la entrada en vigor y el 11 dic 2027 | idem |
| Herramienta «¿Le aplica el CRA y qué le toca primero?» (orientativa) | `cra/aplica.py` = `web/aplica.js` |
| Kit «premium» empaquetado para descarga (kit abierto de PP14 + plantillas extendidas) | `python scripts/empaquetar_kit.py` → `dist/` (fuera de git) |
| Texto de producto para Creem (borrador, no publicado) | `negocio/CREEM-PRODUCTO.md` |
| Contrato con exclusión de asesoría legal y límite de responsabilidad (borrador) | `negocio/CONTRATO.md` |
| Artículo EN «CRA reporting in 24/72 hours for a 5-person dev team» | `negocio/ARTICULO-EN.md` → `/blog/cra-reporting-24-72-hours/` |
| Prospección (borradores EN/ES, sin enviar), CRM y métricas | `negocio/PROSPECCION.md`, `CRM.csv`, `METRICAS.md` |

## Fechas (fuentes oficiales abiertas el 2 dic 2026)
- 11 sep 2026: reporte de vulnerabilidades explotadas activamente e incidentes graves, también de productos ya en el
  mercado. https://digital-strategy.ec.europa.eu/en/policies/cra-reporting · FAQ: https://ec.europa.eu/newsroom/dae/redirection/document/122331
- 11 dic 2027: el resto. https://digital-strategy.ec.europa.eu/en/policies/cra-summary

## Oferta [inferencia, Jeremy debe aprobarla]
Kit US$199 (Inicial) / US$499 (Equipo) vía Creem · Implantación desde US$2.000 (US$2.000–6.000). Oleada 3: no es urgente.

## Verificación (`verificacion/resultados.json`, 2 dic 2026)
- Herramienta usada en el navegador en 6 casos (3 perfiles × EN/ES): resultado idéntico a Python en los 6.
- axe: 0 violaciones en EN, ES y el artículo, claro y oscuro; móvil 390 px sin scroll horizontal; sin errores JS.
- Pruebas: 8/8 OK (incluye 514 combinaciones de respuestas comparadas JS = Python con node).

## Cómo correrlo
```
python scripts/build_site.py && python scripts/verify_site.py   # puerto 4642
python -m unittest discover -s tests -t .
python scripts/empaquetar_kit.py                                # necesita ../pp14-kit-cra
```

Autor: Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com · Licencia MIT
