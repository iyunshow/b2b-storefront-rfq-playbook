# Guía 02 · Los 14 Campos Obligatorios para el Traspaso de Solicitudes RFQ Industriales

> [English](./README.md) · [简体中文](./README.zh-CN.md) · [Deutsch](./README.de.md) · **Español**
> Verificador interactivo gratuito (EN/ZH): [iyunshow.com/tools/rfq-handover/?lang=en](https://iyunshow.com/tools/rfq-handover/?lang=en)

Las cotizaciones industriales se estancan cuando los equipos comerciales reenvían mensajes ambiguos de una línea a ingeniería. Estandarizar la recepción en **14 campos explícitos** divide cada consulta en tres bloques claros: **Hechos Confirmados**, **Brechas Técnicas Pendientes** y **Condiciones Comerciales Sujetas a Confirmación Humana**.

---

## Los 14 Campos Obligatorios

| N.º | Campo | Prioridad | Por Qué su Omisión Retrasa o Distorsiona la Cotización |
|---:|---|---|---|
| 1 | **Contacto y Cargo** | Crítico | Distingue decisores e ingenieros de proyecto de sondeos no calificados |
| 2 | **Empresa Compradora y País** | Crítico | Define marco normativo, estándares eléctricos y corredor logístico |
| 3 | **Producto y Referencia** | Crítico | Delimita serie de catálogo o alcance bajo plano específico |
| 4 | **Aplicación y Fluido** | Recomendado | Evita fallos de compatibilidad por corrosión, temperatura o presión |
| 5 | **Material y Norma** | Crítico | El grado de aleación varía el costo de materia prima entre 1,5x y 3x |
| 6 | **Planos 2D/3D y Tolerancias** | Crítico | Determina tiempo de ciclo CNC, utillaje y tasa de merma |
| 7 | **Acabado y Tratamiento Térmico** | Recomendado | Recubrimientos y temple subcontratados suman 7–14 días al plazo |
| 8 | **Pruebas y Certificado EN 10204 3.1** | Recomendado | Ensayos END, pruebas hidrostáticas y certificados 3.1 impactan el costo unitario |
| 9 | **Cumplimiento Normativo** | Crítico | Confirma requisitos CE, UL/CSA, PED, MDR, CBAM UE o Pasaporte de Baterías |
| 10 | **Volumen Piloto y Anual** | Crítico | Separa economía de lote inicial, precio serie y amortización de moldes |
| 11 | **Fecha Objetivo de Entrega** | Crítico | Sustituye expresiones vagas («urgente») por fechas programables |
| 12 | **Incoterms® 2020 y Puerto Nombrado** | Crítico | Elimina brechas del 12 %–18 % entre EXW, FOB, CIF y DDP |
| 13 | **Embalaje y Etiquetado** | Recomendado | Cajas ISPM-15, protección VCI y límites de palé modifican el volumen de flete |
| 14 | **Límites de Aprobación Humana** | Recomendado | Reserva precios, propiedad de moldes, MOQ, plazos y garantía al equipo autorizado |

---

## Límites Exclusivos de Confirmación Humana

Una hoja de traspaso ordena hechos; nunca emite compromisos vinculantes. El personal técnico y comercial autorizado siempre confirma por escrito:
1. Viabilidad de fabricación y capacidad de tolerancias
2. Precio unitario, costo de herramental, MOQ y vigencia de oferta
3. Plazo de producción y ventana de embarque
4. Alcance real de certificaciones y cláusulas de garantía

Valide archivos JSON sin conexión mediante `python3 tools/rfq_checker.py --input examples/sample_rfq.json --lang es`.

---

[Volver al Índice del Repositorio](../../README.es.md) · Powered by YunShow Interactive ([convert.iyunshow.com](https://convert.iyunshow.com/))
