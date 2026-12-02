// «¿Le aplica el CRA y qué le toca primero?»: misma lógica que cra/aplica.py (tests/test_n17.py compara ambas con node).
// Resultado orientativo, no legal. Se calcula en su navegador; el botón solo abre un correo con sus respuestas.
"use strict";
const N17 = (() => {
  const DIA = 86400000;
  const REPORTE = Date.UTC(2026, 8, 11), GENERAL = Date.UTC(2027, 11, 11);
  const EXCLUIDOS = ["sanitario", "automocion", "aviacion", "marino"];
  const fecha = (s) => { const [y, m, d] = String(s).split("-").map(Number); return Date.UTC(y, m - 1, d); };
  function evaluar(mercadoUe, tipo, comercial, sector, enMercado, sbom, contacto, procesoReporte, ci, productos, hoy) {
    const h = fecha(hoy);
    const n = Math.max(1, Math.min(50, Math.trunc(Number(productos) || 1)));
    const motivos = [];
    let veredicto;
    if (!mercadoUe) { veredicto = "probablemente_no"; motivos.push("sin_mercado_ue"); }
    else if (EXCLUIDOS.includes(sector)) { veredicto = "abogado"; motivos.push("sector_excluido"); }
    else if (tipo === "saas_solo") { veredicto = "abogado"; motivos.push("saas_independiente"); }
    else if (!comercial) { veredicto = "abogado"; motivos.push("codigo_abierto_no_comercial"); }
    else { veredicto = "probable"; motivos.push("producto_digital_ue"); if (tipo === "saas_producto") motivos.push("tratamiento_remoto"); }
    const prioridades = [];
    if (veredicto === "probable") {
      if (enMercado && !procesoReporte) prioridades.push("reporte_ya");
      if (!contacto) prioridades.push("contacto_cvd");
      if (!sbom) prioridades.push("sbom");
      if (!ci) prioridades.push("ci");
      if (!enMercado && !procesoReporte) prioridades.push("reporte_antes_de_lanzar");
      prioridades.push("clasificacion_abogado", "soporte_y_documentacion");
    } else if (veredicto === "abogado") {
      prioridades.push("consulta_abogado");
      if (mercadoUe && !contacto) prioridades.push("contacto_cvd");
    } else if (!contacto) prioridades.push("contacto_cvd");
    let oferta;
    if (veredicto !== "probable") oferta = veredicto === "probablemente_no" && contacto ? "ninguna" : "kit";
    else oferta = n >= 3 || (!ci && !sbom) ? "proyecto" : "kit";
    return { veredicto, motivos, prioridades, dias_reporte: Math.round((h - REPORTE) / DIA), dias_general: Math.round((GENERAL - h) / DIA), oferta };
  }
  return { evaluar };
})();
if (typeof module !== "undefined") module.exports = N17;

if (typeof document !== "undefined") {
  const f = document.getElementById("aplica");
  if (f) {
    const tx = JSON.parse(document.getElementById("datos-aplica").textContent);
    const hoy = new Date().toISOString().slice(0, 10);
    const leer = () => {
      const d = new FormData(f);
      const si = (k) => d.get(k) === "si";
      return N17.evaluar(si("mercado"), d.get("tipo"), si("comercial"), d.get("sector"), si("en_mercado"), si("sbom"), si("contacto"), si("proceso"), si("ci"), d.get("productos"), hoy);
    };
    const pintar = () => {
      const r = leer();
      const v = document.getElementById("r-veredicto");
      v.textContent = tx.veredicto[r.veredicto];
      v.className = "veredicto v-" + r.veredicto;
      document.getElementById("r-motivos").textContent = r.motivos.map((m) => tx.motivos[m]).join(" ");
      const ol = document.getElementById("r-prioridades");
      ol.replaceChildren(...r.prioridades.map((p) => { const li = document.createElement("li"); li.textContent = tx.prioridades[p]; return li; }));
      document.getElementById("r-oferta").textContent = tx.oferta[r.oferta];
      document.getElementById("r-dias").textContent = tx.dias.replace("{r}", r.dias_reporte).replace("{g}", r.dias_general);
    };
    f.addEventListener("input", pintar);
    f.addEventListener("change", pintar);
    pintar();
    f.addEventListener("submit", (ev) => {
      ev.preventDefault();
      const r = leer();
      const lineas = [...f.querySelectorAll("[data-etiqueta]")].map((el) => `${el.dataset.etiqueta}: ${el.tagName === "SELECT" ? el.selectedOptions[0].textContent : el.value}`);
      lineas.push("", `${tx.veredicto_l}: ${tx.veredicto[r.veredicto]}`, ...r.prioridades.map((p, i) => `${i + 1}. ${tx.prioridades[p]}`));
      window.location.href = `mailto:jeremy@jeiperdservices.com?subject=${encodeURIComponent(tx.asunto)}&body=${encodeURIComponent(lineas.join("\n"))}`;
    });
  }
}
