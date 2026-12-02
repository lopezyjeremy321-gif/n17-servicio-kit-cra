# DECISIONES · N17

| Fecha | Decisión | Por qué |
|---|---|---|
| 2026-12-02 | Ajustes de la lista auditada: kit US$199–499, proyecto desde US$2.000, oleada 3, solo fabricantes que operan en inglés/español; el reporte rige desde el 11 sep 2026 y el resto el 11 dic 2027 (preparación, no urgencia). | `LISTA-40-AUDITADA.md` (filas P14 y N17). |
| 2026-12-02 | **[inferencia]** Precios: Kit Inicial US$199, Kit Equipo US$499, Implantación US$2.000–6.000. **Jeremy debe aprobarlo.** | Rango del prompt y de la lista; sin fuente de mercado. |
| 2026-12-02 | **[inferencia]** Embudo de METRICAS.md (100 → 8 → 3 → 1). **Jeremy debe aprobarlo.** | Solo para planificar; se corrige con datos reales. |
| 2026-12-02 | Herramienta orientativa con 10 preguntas y tres salidas («probable», «probablemente no», «dudoso: abogado»). Sector excluido, SaaS independiente y código abierto no comercial mandan a abogado en vez de decir «no aplica». | Fuentes: FAQ de la Comisión (1.9 exclusiones; SaaS y tratamiento remoto) y resumen de la Comisión (código abierto). Evitar opinión legal. |
| 2026-12-02 | Si ya vende y no tiene proceso de reporte, la primera prioridad es el reporte. | Art. 69.3: el art. 14 aplica también a productos puestos en el mercado antes de dic 2027 (FAQ de la Comisión, 5.3). |
| 2026-12-02 | Las multas no aparecen en la página. | Solo las vi en fuentes secundarias; EUR-Lex bloqueó la descarga automática (desafío anti-bots). |
| 2026-12-02 | La cabecera muestra los días a la fecha de publicación (se regeneran en cada build); la herramienta calcula con la fecha real del navegador. | Datos reales y honestos sobre cuándo se calcularon. |
| 2026-12-02 | Las plantillas extendidas del kit premium están en el repo público; lo que se vende es el paquete, la guía, el simulacro grabado y la llamada. | Coherente con un kit open source; Jeremy puede moverlas a un repo privado. |
| 2026-12-02 | Artículo solo en inglés (el prompt lo pide en EN); la página ES enlaza indicando «en inglés». | Alcance del prompt. |
| 2026-12-02 | Fuentes: Anybody 800 y Commissioner (OFL-1.1), Spline Sans Mono compartida con PP14. | No están en la lista de ya usadas. |
| 2026-12-02 | Revisión de textos y borradores: Claude (delegado por Jeremy en el chat, 2026-12-02). | Permiso de revisiones delegadas. |

## 2026-12-02 · Precios aprobados y Creem

- **Precios aprobados por delegación**: Jeremy delegó la aprobación en el chat el 2026-12-02 («sé tú el juez»). Se aprueban los precios ya publicados; se revisan tras el primer cliente real con horas medidas.
- Productos creados en Creem (merchant of record, tienda Jeiperd, modo live, categoría fiscal «Digital goods or service»). Solo productos de precio fijo; lo que es «desde» o a medida sigue por presupuesto.
- Los dos kits entregan `kit-cra-premium-20261202.zip` desde Creem al pagar; el Team añade una nota para reservar la llamada de 30 min.
- La página muestra una sección «Contratar / Buy» generada por `scripts/creem.py` a partir de `negocio/creem-links.json`.

| Producto | Precio | Enlace de pago |
|---|---|---|
| CRA readiness kit · Starter | US$199 | https://www.creem.io/payment/prod_2F6BJ2g55dEMsDUxiuyrdr |
| CRA readiness kit · Team | US$499 | https://www.creem.io/payment/prod_54ezsShWMKR3dpzM6lDiNM |

