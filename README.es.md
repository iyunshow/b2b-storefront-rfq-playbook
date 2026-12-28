# Estándares de Madurez Web B2B y Traspaso de Solicitudes RFQ (`v1.0.0`)

[![Storefront & RFQ CLI CI](https://github.com/iyunshow/b2b-storefront-rfq-playbook/actions/workflows/ci.yml/badge.svg)](https://github.com/iyunshow/b2b-storefront-rfq-playbook/actions/workflows/ci.yml)
[![Release](https://img.shields.io/badge/Versi%C3%B3n-v1.0.0-0A55D6?style=flat-square)](https://github.com/iyunshow/b2b-storefront-rfq-playbook/releases)
[![Licencia: MIT](https://img.shields.io/badge/Licencia-MIT-071525?style=flat-square)](./LICENSE)
[![Idiomas](https://img.shields.io/badge/Idiomas-EN%20%7C%20ZH%20%7C%20DE%20%7C%20Espa%C3%B1ol-08AEDD?style=flat-square)](https://iyunshow.github.io/es/)

> [English](./README.md) · [简体中文](./README.zh-CN.md) · [Deutsch](./README.de.md) · **Español**

Estándares abiertos y neutrales para **auditoría de sitios web industriales B2B (rúbrica de 6 dimensiones y 100 puntos), especificación de 14 campos obligatorios para traspaso RFQ, bancos de preguntas para 6 sectores manufactureros, libros Excel con fórmulas y CLIs de evaluación sin conexión** — mantenidos por **YunShow Interactive Technology (Wuhan) Co., Ltd.**

En nuestra evaluación práctica de 10 fábricas exportadoras en 6 categorías industriales, la madurez promedio de sus sitios web fue de **56 / 100** frente a la **línea de referencia de 75 puntos** que esperan los compradores internacionales. Este repositorio ofrece el sistema completo de evaluación y herramientas deterministas para cerrar esas brechas.

---

## Inicio Rápido — Evalúe su Sitio Web o una RFQ sin Conexión

Solo requiere **Python 3.9+** (biblioteca estándar — cero dependencias externas, cero envíos de red):

```bash
# 1. Calificar un archivo JSON de auditoría de 12 puntos sobre la rúbrica de 100 puntos
python3 tools/storefront_scorer.py --input examples/sample_storefront_audit.json --lang es --format markdown

# 2. Verificar una solicitud RFQ industrial contra los 14 campos obligatorios y generar resumen
python3 tools/rfq_checker.py --input examples/sample_rfq.json --lang es --format markdown
python3 tools/rfq_checker.py --input examples/sample_rfq.json --lang es --format json

# 3. Ejecutar la suite completa de pruebas unitarias
python3 -m unittest discover -s tests -v
```

---

## Directorio de Estándares y Utilidades

| Módulo | Alcance y Utilidad Directa | Idiomas |
|---|---|---|
| [`guides/01-storefront-12-point-audit-rubric/`](./guides/01-storefront-12-point-audit-rubric/README.es.md) | **Rúbrica completa de 12 puntos y 100 puntos** en 6 dimensiones (Confianza 18 · Especificaciones 20 · Fricción 16 · Móvil/Velocidad 14 · Políticas 16 · Búsqueda/IA 16) + referencia de campo 56/100 | ES · EN · ZH · DE |
| [`guides/02-rfq-handover-standard/`](./guides/02-rfq-handover-standard/README.es.md) | **14 Campos Obligatorios de RFQ Industrial** separando hechos confirmados, brechas técnicas pendientes y compromisos sujetos a validación humana | ES · EN · ZH · DE |
| [`guides/03-vertical-qualification-questions/`](./guides/03-vertical-qualification-questions/README.es.md) | Bancos de preguntas de calificación para **6 sectores industriales**: CNC y Maquinaria, Almacenamiento BESS, Ferretería y Válvulas, Médico/IVD, Embalaje y Autopartes | ES · EN · ZH · DE |
| [`templates/`](./templates/) | Libros Excel de 3 hojas con fórmulas (`b2b-rfq-handover-workbook-{es,en,zh-CN,de}.xlsx`) con porcentaje de completitud automático y 8 errores de cotización | ES · EN · ZH · DE |
| [`tools/storefront_scorer.py`](./tools/storefront_scorer.py) | CLI sin dependencias que puntúa sobre 100 y prioriza las dimensiones más débiles | CLI Python 3 |
| [`tools/rfq_checker.py`](./tools/rfq_checker.py) | Verificador determinista de RFQ que genera hojas de traspaso ejecutivas en 4 idiomas | CLI Python 3 |

---

## Herramientas Interactivas y Repositorios Complementarios

- **Calculadora Interactiva de Madurez Web B2B (Español)**: [iyunshow.github.io/es/](https://iyunshow.github.io/es/)
- **Autoevaluación Web Gratuita de 12 Puntos (EN)**: [global.iyunshow.com/audit/self-check/](https://global.iyunshow.com/audit/self-check/)
- **Benchmark Global de Compras Q4 2026 (`N = 753`)**: [`iyunshow/yunshow-export-toolkit`](https://github.com/iyunshow/yunshow-export-toolkit)
- **Manuales de Abastecimiento en China y Cumplimiento UE 2027**: [`iyunshow/china-sourcing-playbooks`](https://github.com/iyunshow/china-sourcing-playbooks)

---

## Licencia y Alcance

Publicado bajo [Licencia MIT](./LICENSE) (citación en [`CITATION.cff`](./CITATION.cff)). Todas las utilidades sin conexión aplican listas de verificación genéricas y transparentes sin código propietario, llamadas externas ni datos de clientes.

Powered by YunShow Interactive · ¿Busca calificación multilingüe de consultas B2B 24/7 en su sitio web? Conozca Dia: https://convert.iyunshow.com/
