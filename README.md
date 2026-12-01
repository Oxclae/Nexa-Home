# Nexa-Home · Documento Vivo NexaRetail — Entrega final

Proyecto integrador del curso de logística y TI. Diseñamos la operación y la venta digital de **Nexa-Home**, la línea de productos de limpieza para el hogar de NexaRetail: desde el pronóstico de demanda hasta la automatización del CD.

**Equipo Brújula:** Yazmín Pérez Hernández (líder S&OP) · Eduardo Ezequiel Hernández Cruz (catálogo y datos) · Martín Caleb Torres Olvera (pronóstico) · César Alejandro Soto García (error de pronóstico y riesgos) · Ángel Misael Vargas Méndez (gráficos e interpretación) · Emir Sebastián Martínez Zamora (hipótesis y redacción).

> Todos los datos son ficticios o supuestos del equipo, con fines académicos.

## La historia en una línea
**Demanda → abastecimiento → CD → analítica y riesgos → BI → venta digital → IA → MVP → automatización.**
La idea que une todo: *prometer bien y cumplir lo que prometemos.*

## Producto estrella
**HOM-MULTI-1L** · limpiador multiusos de 1 L, vendido en **cajas de 12 botellas**.

## Secciones 0 a 14 (plantilla de entrega final)
| Módulo | Carpeta | Tema | Resultado clave |
|---|---|---|---|
| — | `00-resumen-ejecutivo` | Resumen ejecutivo | 3 decisiones: comprar/surtir, vender, tecnología |
| I · Logística 4.0 | `01-demanda-pronostico` | Demanda y pronóstico | M13: 148.7 (MA) / 145.8 (SES) cajas, sin fuga |
| I · Logística 4.0 | `02-nearshoring-abastecimiento` | Nearshoring y abastecimiento | TCO −11 %, lead time 40 → 4 días |
| I · Logística 4.0 | `03-centro-distribucion` | Centro de distribución | Recorrido −71 %; 3 KPIs del CD |
| I · Logística 4.0 | `04-analitica-logistica` | Analítica logística | Semana crítica S7: OTIF 79.5 %; plan 30 días |
| I · Logística 4.0 | `05-trazabilidad-riesgos` | Trazabilidad y FMEA | Riesgo n.º 1: reabasto tardío (RPN 245 → 42) |
| II · Negocios y marketing | `06-business-intelligence` | Business Intelligence | Esquema estrella; 3 insights |
| II · Negocios y marketing | `07-marketing-digital` | Marketing digital | "Tu casa limpia, sin vueltas." |
| II · Negocios y marketing | `08-ecommerce` | E-commerce | +50 pedidos/mes; corte 14:00 |
| II · Negocios y marketing | `09-crm-plan-comercial` | CRM y plan comercial | 3 clientes = 50 % de la venta |
| III · TI e innovación | `10-ia-generativa` | IA generativa y gobernanza | Prompt maestro; reglas PII |
| III · TI e innovación | `11-machine-learning` | Machine learning | MAPE 5.8 % vs 7.3 % (baseline) |
| III · TI e innovación | `12-mvp-arquitectura` | MVP y arquitectura | 8 historias MoSCoW; mock con 3 KPIs |
| III · TI e innovación | `13-automatizacion` | Automatización | −28.6 h y −$2,431 al mes |
| III · TI e innovación | `14-integracion-seguridad` | Git, seguridad y presentación | Checklists, historial de commits, presentación 10 min |

Cada carpeta tiene su `README.md` con lo que se entrega y sus archivos. `anexos/` guarda el modelo de clasificación de retrasos (notebook y datos ficticios) y las capturas del taller. `docs/` guarda el reporte final (Word) y el Documento Vivo (Excel).

## Cómo correr el código
- **Notebooks:** abrir en Google Colab (Archivo → Subir cuaderno) y ejecutar todo. El de clasificación (`anexos/`) pide subir su CSV; el de ventas (`11-machine-learning/`) ya trae los datos.
- **Automatización:** desde `13-automatizacion/`, correr `python alerta_stock_bajo.py` (lee el inventario de picking y genera las órdenes de reabasto y el log).

## Modelo y Límites
Los modelos se probaron con pocos datos ficticios (10 pedidos en el de retrasos; 2 meses en el de ventas). Sirven como apoyo para decidir, no para decidir solos: no los usamos en temporadas pico (diciembre, Buen Fin) ni ante eventos que no conocen, y se reentrenan con datos nuevos.

## Uso de IA
Usamos IA generativa para borradores de texto, código y guiones, con nuestro prompt maestro ("no inventar cifras"). Todas las cifras salen del Documento Vivo y una persona del equipo revisa todo antes de entregar. Nunca subimos datos personales, de pago, contraseñas ni información confidencial (ver Sección 10).
