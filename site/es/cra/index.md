---
title: "Kit de preparación CRA para software e IoT | Jeiperd"
description: "¿Le aplica el Reglamento de Ciberresiliencia? Herramienta orientativa gratis, kit de US$199–499 e implantación a precio fijo. Compruebe si le aplica."
url: "https://n17-servicio-kit-cra.vercel.app/es/cra/"
lang: "es"
updated: "2026-12-04"
---

## ¿Le aplica el CRA y qué le toca primero?

Diez respuestas rápidas. El resultado es orientativo, no asesoría legal: el ámbito y la clasificación requieren un abogado. Se calcula en su navegador; el botón solo abre un correo con sus respuestas.

Orientación

—

Por qué

Qué le toca primero

Lo que mejor encaja

## Plazos

| Fecha | Qué aplica | Fuente |
| 11 sep 2026 | Reportar vulnerabilidades explotadas activamente e incidentes graves: alerta temprana 24 h, notificación 72 h, informe final 14 días después de la corrección (vulnerabilidad) o un mes tras la notificación (incidente). También de productos ya en el mercado. | [Comisión Europea](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) · [FAQ](https://ec.europa.eu/newsroom/dae/redirection/document/122331) |
| 11 dic 2027 | Requisitos esenciales, gestión de vulnerabilidades, documentación técnica, evaluación de conformidad, marcado CE. | [Comisión Europea](https://digital-strategy.ec.europa.eu/en/policies/cra-summary) · [FAQ](https://ec.europa.eu/newsroom/dae/redirection/document/122331) |

## Qué cubre el kit y qué requiere un abogado

### El kit y yo cubrimos

- SBOM firmado (CycloneDX + SPDX) en cada versión
- Escaneo y registro de vulnerabilidades, VEX
- Política de divulgación coordinada y security.txt
- Runbook de reporte 24/72 h, borradores y simulacro
- Distribución segura: artefactos firmados

### Lo deciden usted y un abogado

- Si el CRA aplica a su producto
- Clasificación: por defecto, importante (anexo III) o crítico (anexo IV)
- Evaluación de riesgos y periodo de soporte
- Evaluación de conformidad, declaración UE, marcado CE

## Oferta

### Kit · Inicial

US$199

- Workflow de GitHub Actions: SBOM, escaneo, firma sin claves
- Generador y validador de security.txt
- Política CVD EN + ES
- Runbook y borradores de reporte
- Guía paso a paso

### Kit · Equipo

US$499

- Todo lo del Inicial
- Plantillas de aviso, periodo de soporte y registro
- Simulacro grabado paso a paso
- Una llamada de revisión de 30 minutos

### Implantación

desde US$2.000

- Montado en su CI por pull request
- Su security.txt y su política CVD publicados
- Simulacro de reporte con su equipo
- Registro y VEX iniciados
- US$2.000–6.000 según nº de productos

Precios de apertura, a validar con los primeros clientes. Solo para equipos que trabajan en español o inglés.

## Prueba: el kit abierto, probado

- 3 versiones del producto demo, 113 componentes cada una, SBOM CycloneDX y SPDX firmados: 6/6 firmas verifican y un SBOM alterado no verifica.
- La dependencia sembrada (pyyaml 5.3.1, CVE-2020-14343, Critical) se detectó solo en la v1.1.0 y desapareció en la v1.2.0.
- Consulta al catálogo CISA KEV: no figura. El simulacro supuso pruebas de explotación y generó los 3 borradores: alerta 2026-11-13, notificación 2026-11-15, informe final 2026-12-04.
- Criterios de verificación cumplidos: 15/15.

[Vea el caso PP14](https://pp14-kit-cra.vercel.app/es/kit-cra/) [Artículo (en inglés): CRA reporting in 24/72 hours for a 5-person dev team](https://n17-servicio-kit-cra.vercel.app/blog/cra-reporting-24-72-hours/)

## Lo que no hago

- Asesoría legal, clasificación del producto ni evaluación de conformidad
- Decir que su producto cumple la ley
- Enviar nada a ENISA ni a un CSIRT en su nombre
- Trabajar en alemán o francés

## Documentos

- [Contrato del proyecto (borrador)](https://n17-servicio-kit-cra.vercel.app/docs/CONTRATO.md)
- [Ficha del kit digital (borrador)](https://n17-servicio-kit-cra.vercel.app/docs/CREEM-PRODUCTO.md)
- [Kit: guía paso a paso](https://n17-servicio-kit-cra.vercel.app/docs/kit-premium/GUIA-PASO-A-PASO.md)
- [Kit: plantilla de aviso de seguridad](https://n17-servicio-kit-cra.vercel.app/docs/kit-premium/AVISO-SEGURIDAD.md)
- [Kit: declaración de periodo de soporte](https://n17-servicio-kit-cra.vercel.app/docs/kit-premium/PERIODO-SOPORTE.md)
- [Kit: registro de vulnerabilidades (CSV)](https://n17-servicio-kit-cra.vercel.app/docs/kit-premium/REGISTRO-VULNERABILIDADES.csv)

## Preguntas

### Somos 4 personas. ¿Esto también nos aplica?

Sí: el reporte no tiene exención por tamaño. Según el resumen de la Comisión, a micro y pequeñas empresas no se les puede multar por no cumplir la alerta temprana de 24 h, pero el resto de plazos sí aplica.

### Solo tenemos un SaaS.

Un SaaS independiente en general no es un producto con elementos digitales. Si su nube es el backend que necesita un dispositivo o una app, puede entrar como tratamiento remoto de datos. Consúltelo con un abogado.

### ¿Necesita acceso a nuestro código?

Para el proyecto, lectura del repositorio y permiso para abrir pull requests. Nunca acceso a producción.

### ¿Cuánto cuesta el kit de preparación para el CRA para un equipo pequeño de software o IoT?

El kit Inicial cuesta US$199 y el kit Equipo, US$499. La implantación en su CI parte de US$2.000 y va de US$2.000 a 6.000 según el número de productos; son precios de apertura, a validar con los primeros clientes.

### ¿Qué diferencia hay entre el kit Inicial de US$199 y el kit Equipo de US$499?

El Inicial trae el workflow de GitHub Actions para SBOM, escaneo y firma sin claves, el generador de security.txt, la política CVD en español e inglés, borradores de reporte y una guía paso a paso. El Equipo suma plantillas de aviso, soporte y registro, un simulacro grabado y una llamada de revisión de 30 minutos.

### ¿Qué decisiones del Reglamento de Ciberresiliencia quedan para mí y mi abogado y no las cubre el kit?

Si el CRA aplica a su producto, su clasificación (por defecto, importante o crítico), la evaluación de riesgos y el periodo de soporte, y la evaluación de conformidad, la declaración UE y el marcado CE. La herramienta de orientación de la página no es asesoría legal.

### ¿Envía usted nuestra alerta temprana de 24 horas a ENISA o a un CSIRT?

No. El kit le da un runbook de reporte 24/72 h, borradores y un simulacro, pero no envío nada a ENISA ni a un CSIRT en su nombre.

### ¿Qué incluye la implantación del CRA además del kit?

Se monta en su CI por pull request, se publican su security.txt y su política CVD, se hace un simulacro de reporte con su equipo y se inician el registro y el VEX. Cuesta desde US$2.000, entre US$2.000 y 6.000 según el número de productos.

### ¿Puede ayudar a un equipo que trabaja en alemán o francés a prepararse para el CRA?

No. El servicio es solo para equipos que trabajan en español o inglés; trabajar en alemán o francés está entre lo que no hago.

### ¿Desde cuándo se aplica el reporte de vulnerabilidades del Reglamento de Ciberresiliencia?

El reporte de vulnerabilidades explotadas activamente e incidentes graves se aplica desde el 11 de septiembre de 2026. El reglamento entró en vigor el 10 de diciembre de 2024 y todo lo demás se aplica desde el 11 de diciembre de 2027.

### ¿La obligación de reporte del CRA cubre productos que ya vendimos antes de 2027?

Sí. Según las preguntas frecuentes de la Comisión, el reporte también cubre los productos que ya están en el mercado, no solo los que se comercialicen después de diciembre de 2027.

### ¿Qué plazos fija el CRA cuando sabemos que una vulnerabilidad se explota activamente?

Una alerta temprana en 24 horas desde que se tiene conocimiento, una notificación en 72 horas y un informe final a más tardar 14 días después de que haya una medida correctora.

### ¿En qué se diferencia reportar un incidente grave de reportar una vulnerabilidad en el CRA?

La alerta de 24 horas y la notificación de 72 son iguales, pero el informe final de un incidente grave vence un mes después de la notificación, en lugar de 14 días tras la corrección.

### ¿Dónde se envían los reportes de vulnerabilidades del CRA?

A través de la Plataforma Única de Notificación de ENISA. El kit prepara borradores y un runbook, pero ustedes los aprueban y los envían.

### ¿Un hallazgo del escáner cuenta como vulnerabilidad explotada activamente en el CRA?

No. Según las preguntas frecuentes de la Comisión, hacen falta pruebas fiables de que un actor malicioso la usó; un aviso del escáner o el reporte de buena fe de un investigador sin indicios de explotación no basta. Se corrige igual, pero no hay que notificarlo.

### ¿Qué debe tener listo un equipo pequeño antes de su primera noche de reporte del CRA?

Un SBOM firmado por versión, un escáner que corra sobre esos SBOM, security.txt y política de divulgación, un responsable y un suplente con acceso a la plataforma, su CSIRT anotado y tres borradores rellenados.

### ¿Qué me dice la herramienta gratuita de orientación sobre el CRA de la página?

Diez preguntas rápidas dan uno de tres resultados: probable, probablemente no o dudoso y para consultar con un abogado, además de qué hacer primero y la oferta que encaja. Corre en su navegador y es una orientación, no asesoría legal.

### ¿Por qué la herramienta manda algunos casos a un abogado en lugar de decir que el CRA no aplica?

Los productos con ley sectorial propia, el SaaS independiente y el código abierto no comercial dependen de detalles que la herramienta no puede juzgar, así que los marca como dudosos y sugiere consultar con un abogado.

### ¿El software de mi dispositivo médico o de un vehículo entra en el CRA o en su ley sectorial?

Los productos cubiertos por leyes sectoriales como dispositivos médicos, vehículos de motor, aviación civil o equipos marinos pueden quedar excluidos, y la herramienta los marca para que un abogado lo confirme.

### Ya vendemos un dispositivo conectado y no tenemos proceso de reporte: ¿qué va primero?

El reporte. Ya se aplica a los productos en el mercado, así que la herramienta pone un responsable, un suplente, borradores y un simulacro por delante de los requisitos de diciembre de 2027.

### ¿Qué es un SBOM y por qué el kit del CRA genera dos formatos?

Un SBOM es la lista de todos los componentes de una versión. El kit produce CycloneDX y SPDX, los dos formatos habituales, para saber qué versiones llevan una librería vulnerable con una búsqueda y no excavando.

### ¿Qué herramientas usa el workflow de GitHub Actions del kit?

Syft genera los SBOM en CycloneDX y SPDX, Grype los escanea en busca de vulnerabilidades y cosign de Sigstore los firma sin claves de larga duración, en cada tag.

### ¿Qué significa la firma sin claves con Sigstore para nuestros artefactos?

Los artefactos se firman con una credencial de vida corta ligada a la identidad de su CI, en lugar de una clave privada que hay que guardar y proteger. Así cualquiera puede verificar que el SBOM o el artefacto salió de su pipeline y no se alteró.

### ¿Qué es un documento VEX y por qué llevarlo junto al registro de vulnerabilidades?

VEX indica si cada vulnerabilidad conocida afecta en la práctica a su producto, por ejemplo no afectado, afectado, corregido o en investigación. Muestra a clientes y al propio equipo el estado honesto de cada hallazgo.

### ¿Qué es security.txt y el kit comprueba que el nuestro es válido?

security.txt es un archivo pequeño en /.well-known/security.txt que indica a los investigadores cómo reportar vulnerabilidades, definido en el RFC 9116. El kit trae un generador y un validador contra ese RFC.

### ¿Qué dice una política de divulgación coordinada de vulnerabilidades?

Cómo pueden los investigadores reportarle una vulnerabilidad, qué respuesta pueden esperar y cómo se coordinan la corrección y la publicación. El kit incluye una en español e inglés.

### ¿Durante cuánto tiempo hay que dar actualizaciones de seguridad a un producto según el CRA?

El CRA pide fijar y declarar un periodo de soporte; las preguntas frecuentes de la Comisión hablan de al menos cinco años, salvo que se espere un uso más corto. El kit Equipo trae una plantilla de declaración y la duración se decide con su abogado.

### ¿Qué diferencia hay entre productos por defecto, importantes y críticos en el CRA?

La mayoría son por defecto; los del anexo III son importantes y los del anexo IV críticos, lo que cambia la vía de evaluación de conformidad. El kit no clasifica su producto; eso es cosa suya y de un abogado.

### ¿Cómo se probó el kit del CRA antes de venderlo?

Con un termostato ficticio de 3 versiones de 113 componentes cada una: 6 de 6 firmas verifican, un SBOM alterado falla y una CVE crítica sembrada se encontró solo en la versión que la tenía. Criterios de verificación cumplidos: 15 de 15.

### ¿Qué produjo el simulacro de reporte del CRA en el caso de estudio?

Suponiendo pruebas de explotación el 12 de noviembre, produjo los tres borradores con sus vencimientos: alerta temprana el 13, notificación el 15 y, con la corrección publicada el 20, informe final el 4 de diciembre.

### ¿El termostato del caso de estudio es un producto real de un cliente?

No. Es un producto ficticio hecho en el kit abierto de PP14, con una dependencia vulnerable fijada a propósito para probar el pipeline.

### ¿Por qué el caso de estudio deja nueve avisos de dependencias en investigación?

El escáner encontró nueve avisos reales en dependencias de Express y zod que nadie había revisado, así que siguen visibles como «en investigación» en el VEX. Es el estado honesto de muchos equipos pequeños y el registro lo hace visible.

### ¿Qué es el catálogo KEV de CISA y por qué consultarlo en un simulacro del CRA?

Es la lista de CISA de vulnerabilidades que se sabe que se explotan. Consultarla es una señal rápida; en el caso de estudio la CVE sembrada no aparecía, así que por sí sola no obligaría a reportar.

### ¿El kit de preparación para el CRA es de código abierto?

El kit base es el proyecto abierto PP14 y las plantillas ampliadas están en un repositorio público con licencia MIT; lo que se paga es el kit empaquetado, la guía, el simulacro grabado y, en Equipo, la llamada de revisión.

### ¿Cómo se entrega el kit del CRA después de pagar?

Los dos kits se entregan como un archivo zip desde Creem al pagar; el kit Equipo añade una nota para reservar la llamada de revisión de 30 minutos.

### ¿La implantación del CRA incluye pruebas de intrusión o acceso a producción?

No. Excluye pruebas de intrusión y cualquier acceso a sistemas de producción; el trabajo se hace en su repositorio mediante pull requests que usted revisa.

### ¿Qué acceso a nuestro repositorio necesita la implantación?

Una invitación con el permiso mínimo necesario; cada cambio llega como pull request que revisa su equipo, ningún secreto se copia fuera de sus sistemas y el acceso se retira al terminar.

### ¿Cuándo se considera entregada la implantación del CRA?

Cuando una versión de prueba publica su SBOM firmado y verificado, el escaneo corre, security.txt valida contra el RFC 9116 y el simulacro se ha hecho con su equipo, con borradores y plazos listos.

### ¿Cómo se paga la implantación del CRA?

Es un precio fijo acordado antes de empezar, 50 % al inicio y 50 % a la entrega, con Creem o por transferencia.

### ¿Nuestras vulnerabilidades e incidentes se mantienen confidenciales durante el proyecto?

Sí. El código, las vulnerabilidades y los incidentes son confidenciales durante el contrato y 3 años después, y los hallazgos no se divulgan sin su acuerdo por escrito.

### ¿Puedo cancelar el proyecto del CRA antes de empezar y recuperar el anticipo?

Sí, según los términos del sitio, si cancela antes de que empiece el trabajo se le devuelve lo pagado menos las comisiones del procesador de pago; después, se cobra el trabajo hecho hasta ese día.

### ¿De quién son los workflows de CI y los documentos hechos para nuestro producto?

Una vez pagados por completo, los entregables hechos para usted son suyos; Jeiperd Solutions conserva sus herramientas y plantillas propias, y el código abierto mantiene su licencia.

### ¿Dirá usted que nuestro producto cumple el CRA después de la implantación?

No. Nada aquí afirma que un producto cumpla el Reglamento (UE) 2024/2847; el trabajo prepara su reporte y su gestión de vulnerabilidades, y las decisiones de cumplimiento son suyas y de su abogado.

### ¿El kit cubre la declaración UE de conformidad y el marcado CE?

No. La evaluación de conformidad, la declaración UE y el marcado CE quedan fuera y los resuelve usted con un abogado.

### ¿El kit trae una calculadora de plazos para los reportes de 24 y 72 horas?

Sí, el runbook de reporte del artículo 14 viene con borradores para la alerta de 24 horas, la notificación de 72 horas y el informe final, y una calculadora de plazos.

### ¿Qué es un CSIRT y a cuál tendríamos que reportar?

Un CSIRT es un equipo nacional de respuesta a incidentes de seguridad informática. El artículo recomienda dejar anotado el CSIRT de su establecimiento principal en la UE antes de necesitarlo.

### ¿Hay algún artículo que explique paso a paso el reporte del CRA para un equipo pequeño?

Sí, el artículo sobre el reporte del CRA en 24/72 horas para un equipo de 5 personas explica el proceso probado con el producto demo. Está en inglés y es un consejo operativo, no asesoría legal.

### ¿El kit Inicial sirve si nuestras versiones se compilan sin CI?

El workflow del kit Inicial corre en GitHub Actions en cada tag, así que supone CI. La herramienta de orientación pregunta si compilan en CI para sugerir si encaja mejor el kit o la implantación.

### ¿Por qué el precio de la implantación va de US$2.000 a US$6.000?

El precio depende del número de productos y repositorios que haya que montar; se fija por escrito antes de empezar.

### ¿Trabaja con equipos de fuera de la UE que venden en la UE?

Sí, el servicio es para pequeños fabricantes de software e IoT que venden en la UE, estén donde estén, siempre que el equipo trabaje en español o inglés.

### ¿Dónde está usted y cuándo podemos hablar?

Soy Jeremy López, de Jeiperd Solutions, en República Dominicana (UTC-4). Puede reservar una llamada de 15 minutos o escribir por correo.

### ¿Quién responde si una autoridad nos multa después de la implantación?

El contrato en borrador excluye multas, sanciones y decisiones de autoridades y limita la responsabilidad total al importe pagado por el proyecto. Prepara su proceso; no hace que su producto cumpla.

### ¿La llamada de revisión de 30 minutos del kit Equipo puede ser en español?

Sí, la llamada de revisión puede ser en español o en inglés.

## Contratar

Pago seguro con Creem (comercio registrado: se ocupa de impuestos y facturas). Lo marcado «50% deposit» se paga dos veces: al empezar y a la entrega. Lo que va con presupuesto a medida se paga con un enlace que va con su presupuesto.

- [CRA readiness kit · Starter · US$199](https://www.creem.io/payment/prod_2F6BJ2g55dEMsDUxiuyrdr)
- [CRA readiness kit · Team · US$499](https://www.creem.io/payment/prod_54ezsShWMKR3dpzM6lDiNM)

## Contacto

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Agenda 15 minutos](https://cal.com/viralclip-studio/15min)
