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

Cada carpeta numerada tiene su `README.md` con lo que se entrega y sus archivos. `anexos/` guarda el modelo de clasificación de retrasos (notebook y datos ficticios) y las capturas del taller. `docs/` guarda el reporte final (Word) y el Documento Vivo (Excel).

## Cómo correr el código
- **Entorno local:** instalar Python 3.10 o superior y ejecutar `python -m pip install -r requirements.txt` desde la raíz. Para el notebook de retrasos, colocar el CSV en el directorio de trabajo (en Colab, subirlo manualmente).
- **Notebooks:** abrir en Google Colab (Archivo → Subir cuaderno) y ejecutar todo. El de clasificación (`anexos/`) pide subir su CSV; el de ventas (`11-machine-learning/`) ya trae los datos.
- **Automatización:** desde `13-automatizacion/`, correr `python alerta_stock_bajo.py` (lee el inventario de picking y genera las órdenes de reabasto y el log).

## Modelo y Límites
Los modelos se probaron con pocos datos ficticios (40 pedidos en el de retrasos (10 de prueba); 12 meses en el de ventas (2 de prueba)). Sirven como apoyo para decidir, no para decidir solos: no los usamos en temporadas pico (diciembre, Buen Fin) ni ante eventos que no conocen, y se reentrenan con datos nuevos.

## Uso de IA
Usamos IA generativa para borradores de texto, código y guiones, con nuestro prompt maestro ("no inventar cifras"). Todas las cifras salen del Documento Vivo y una persona del equipo revisa todo antes de entregar. No usamos datos personales de clientes, datos de pago, contraseñas ni información confidencial (ver Sección 10).


## Seguridad y datos de prueba

Los datos operativos y comerciales de Nexa-Home son ficticios o supuestos académicos. Los 40 pedidos del CSV de retrasos, las ventas y el inventario de picking son ejemplos de prueba; no corresponden a clientes ni operaciones reales. Los nombres de los integrantes se incluyen únicamente como créditos académicos.

- El archivo `.gitignore` excluye credenciales, archivos `.env`, llaves privadas, datos reales y archivos temporales. No sustituye la revisión del historial antes de publicar.
- Los pedidos se identifican mediante códigos como `PED-0001`, sin nombres de clientes ni datos bancarios.
- El script valida entradas de inventario y registra excepciones para revisión manual. Las alertas de WhatsApp son simuladas en consola; no se envían mensajes reales.
- La política de IA prohíbe compartir información confidencial y exige revisión humana de las salidas.
- El MVP contempla control de acceso por roles y validación de entradas como requisitos de diseño, no como controles desplegados en producción.
- Se recomienda mantener el repositorio privado, compartirlo con el docente, activar la verificación en dos pasos y revisar los cambios mediante pull requests. Estos controles de GitHub deben confirmarse al publicar.

Consultar [checklist de seguridad](14-integracion-seguridad/CHECKLISTS.md).
