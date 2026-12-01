# Nexa-Home · Documento Vivo NexaRetail (README v1)

Proyecto en equipo del curso de logística y TI. Diseñamos la operación y la venta digital de **Nexa-Home**, la línea de productos de limpieza para el hogar de NexaRetail, desde el pronóstico de demanda hasta el CRM.

**Equipo Brújula:** Yazmín Pérez Hernández (líder S&OP), Eduardo Ezequiel Hernández Cruz (catálogo y datos), Martín Caleb Torres Olvera (pronóstico), César Alejandro Soto García (error de pronóstico y riesgos), Ángel Misael Vargas Méndez (gráficos e interpretación) y Emir Sebastián Martínez Zamora (hipótesis y redacción).

> Todos los datos del proyecto son ficticios o supuestos del equipo para fines académicos.

## Producto estrella
**HOM-MULTI-1L**, limpiador multiusos de 1 L, vendido en **cajas de 12 botellas**.

## Módulo I · Logística
| Sección | Qué hicimos | Resultado clave |
|---|---|---|
| 1 · Pronóstico | Promedio móvil (n = 3) y suavizado exponencial (α = 0.3), sin fuga de información | Pronóstico M13: 148.7 cajas (MA) y 145.8 cajas (SES) |
| 2 · Abastecimiento | Mapa Tier 1 / Tier 2 / CD, matriz país-riesgo y nearshoring del atomizador | Riesgo: México 1.40, EE. UU. 2.60, China 3.85. Ahorro de $834 al año (11 %) y lead time de 40 a 4 días |
| 3 · Centro de distribución | Layout en U, ubicaciones ABC, flujo del pedido y KPIs | Recorrido de 85 m a 24.4 m por pedido (−71 %). Metas: exactitud 98.5 %, ciclo ≤ 4 h, ≤ $12.40 por caja |

## Módulo II · TI y venta digital
| Sección | Qué hicimos | Resultado clave |
|---|---|---|
| Modelo predictivo | Clasificación: ¿el pedido sale con retraso? (árbol de decisión, 40 pedidos) | Exactitud 90 % contra 70 % de la línea base |
| 7 · Marketing | Personas, calendario de contenido y posicionamiento | Eslogan: "Tu casa limpia, sin vueltas." |
| 8 · E-commerce | Wireframes, promesa de entrega y devoluciones | +0.5 pp de conversión = 50 pedidos extra al mes |
| 9 · CRM y plan comercial | RFM, pipeline, carrito abandonado y plan digital | 3 clientes = 50 % de la venta. Meta: $720,000 en 6 meses |
| 10 · IA generativa | Política de uso de IA y este README | Toda salida de IA la revisa una persona |

## Archivos
- `Documento Vivo Nexa-Home.xlsx`: todas las secciones del proyecto.
- `datos_retrasos_pedidos_nexahome.csv`: datos del modelo predictivo.
- `matriz_confusion.png`: resultado del modelo.

## Modelo y Límites
El modelo se probó con solo 10 pedidos ficticios; sirve como alerta temprana, no para decisiones sin revisión. Ver la sección completa en el Documento Vivo.

## Uso de IA
Usamos IA generativa para borradores de texto, código y guiones. Las cifras salen siempre del Documento Vivo y una persona del equipo revisa todo antes de entregar (ver Sección 10).
