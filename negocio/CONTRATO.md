# Contrato de proyecto · Implantación de preparación CRA (BORRADOR)

> Borrador para revisar con un abogado antes del primer uso. Jeremy debe aprobarlo. Versión EN al final (resumen).

**Partes:** Jeremy López (Jeiperd Solutions, República Dominicana), «el Proveedor»; ______, «el Cliente».

## 1. Objeto
El Proveedor implanta en el repositorio del Cliente: (a) generación de SBOM (CycloneDX y SPDX) en cada versión;
(b) escaneo de vulnerabilidades sobre el SBOM; (c) firma de artefactos con Sigstore/cosign; (d) política de divulgación
coordinada y security.txt; (e) runbook de reporte del art. 14 con plantillas de 24 h, 72 h e informe final; (f) un
simulacro de reporte con el equipo del Cliente; (g) registro de vulnerabilidades y VEX.

## 2. Exclusiones (importante)
- **No es asesoría legal.** El Proveedor no clasifica el producto (por defecto, importante, crítico), no realiza la
  evaluación de riesgos ni la de conformidad, no redacta la declaración UE de conformidad ni decide el marcado CE.
- El Proveedor **no afirma que el producto cumpla** el Reglamento (UE) 2024/2847 ni ninguna otra norma.
- El Proveedor nunca envía notificaciones a ENISA ni a ningún CSIRT: prepara borradores que el Cliente aprueba y envía.
- No incluye pruebas de intrusión ni acceso a sistemas de producción.

## 3. Acceso
Acceso al repositorio por invitación con el mínimo permiso necesario; los cambios llegan por pull request que revisa el
Cliente. Ningún secreto se copia fuera de los sistemas del Cliente. El acceso se retira al terminar.

## 4. Plazos y precio
Plazo estimado: ____ semanas desde el acceso. Precio fijo: US$ ____ [inferencia: US$2.000–6.000 según nº de productos y
repositorios]. 50 % al inicio y 50 % a la entrega, vía Creem o transferencia.

## 5. Aceptación
Entrega aceptada cuando: una versión de prueba publica su SBOM firmado y verificado; el escaneo corre; security.txt valida
contra RFC 9116; el simulacro se ha hecho con el equipo y los borradores tienen sus plazos.

## 6. Confidencialidad
Toda la información del Cliente (código, vulnerabilidades, incidentes) es confidencial durante el contrato y 3 años después.
Las vulnerabilidades encontradas no se divulgan sin acuerdo escrito del Cliente.

## 7. Límite de responsabilidad
La responsabilidad total del Proveedor se limita al importe pagado por este proyecto. El Proveedor no responde de multas,
sanciones o decisiones de autoridades, ni de daños indirectos.

## 8. Ley y jurisdicción
______ (a definir con el abogado).

---
**EN summary:** fixed-price implementation of SBOM, scanning, signing, CVD policy, security.txt, reporting runbook, a drill
and a register. **Not legal advice; no statement of compliance; product classification and conformity assessment are
excluded; nothing is ever sent to ENISA on the client's behalf.** Liability capped at the fees paid.
