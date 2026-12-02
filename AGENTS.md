# AGENTS.md · N17 servicio y kit CRA

| Qué | Dónde / comando |
|---|---|
| Lógica de la herramienta «¿le aplica?» | `cra/aplica.py` (fuente) = `web/aplica.js` (tests comparan con node) |
| Sitio | `python scripts/build_site.py` → `site/` (Vercel `n17-servicio-kit-cra`, raíz `site`) |
| Verificación | `python scripts/verify_site.py` (puerto 4642) → `verificacion/resultados.json` |
| Kit premium | `python scripts/empaquetar_kit.py` → `dist/` (fuera de git; necesita `../pp14-kit-cra`) |
| Negocio (borradores) | `negocio/` |
| Pruebas | `python -m unittest discover -s tests -t .` |

## Reglas
- No enviar, publicar ni vender nada sin aprobación de Jeremy (prospección, Creem, comunidades).
- No dar asesoría legal ni decir que un producto «cumple»; la herramienta es orientativa.
- Solo fabricantes que operan en inglés o español (lista auditada).
