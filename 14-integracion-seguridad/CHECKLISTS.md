# Checklists de cierre · Equipo Brújula

## 1. Revisión cruzada del repositorio (10 ítems)

| # | Ítem | Revisa | OK |
|---|---|---|---|
| 1 | README.md explica el proyecto, el equipo, las secciones 1–13 y cómo correr el código. | Emir | ☐ |
| 2 | La estructura de carpetas es clara (docs, data, notebooks, src, img) y coincide con el README. | Eduardo | ☐ |
| 3 | El Documento Vivo tiene las secciones 1 a 13 completas, con índice y en orden. | Yazmín | ☐ |
| 4 | Las cifras del README y la presentación coinciden con el Documento Vivo (sin números inventados). | César | ☐ |
| 5 | Las fórmulas del Excel no tienen errores (#¡REF!, #¡DIV/0!) y recalculan bien. | Martín | ☐ |
| 6 | Los notebooks corren de principio a fin en Colab sin errores. | Ángel | ☐ |
| 7 | El script de automatización corre y genera su log y sus órdenes. | Eduardo | ☐ |
| 8 | Las imágenes y diagramas se ven, tienen título y se entienden. | Ángel | ☐ |
| 9 | Los nombres de archivos son claros, sin espacios raros ni versiones duplicadas. | Emir | ☐ |
| 10 | La presentación dura 10 minutos y cada integrante sabe su parte. | Yazmín | ☐ |

## 2. Checklist de seguridad

| # | Control | Evidencia | OK |
|---|---|---|---|
| 1 | No hay contraseñas, llaves de API ni archivos .env en el repositorio. | El .gitignore excluye .env, *.key y credenciales | ☐ |
| 2 | No hay datos personales reales de clientes ni de empleados (solo datos ficticios o anonimizados). | Clientes como C01, PED-0001 | ☐ |
| 3 | No hay datos de pago (tarjetas, cuentas) en ningún archivo. | Los pagos se describen vía pasarela PCI DSS | ☐ |
| 4 | El repositorio es privado o solo se comparte con el docente. | Configuración de GitHub | ☐ |
| 5 | Los cambios se hacen en ramas y se integran con Pull Request revisado por otro integrante. | Nadie hace commit directo a main | ☐ |
| 6 | Se revisaron riesgos OWASP básicos en el MVP: control de acceso por roles, validación de datos de entrada y nada de datos sensibles en texto plano. | OWASP Top 10 (consciencia) | ☐ |
| 7 | El script valida datos y registra excepciones en lugar de detenerse. | log_automatizacion.txt | ☐ |
| 8 | Todo lo generado con IA fue revisado por una persona y no se subió información confidencial a herramientas públicas. | Política de IA, Sección 10 | ☐ |
| 9 | Las cuentas del equipo (GitHub, Google) usan verificación en dos pasos. | Cada integrante | ☐ |
| 10 | Los archivos descargados se revisan antes de abrirlos o ejecutarlos. | Buena práctica | ☐ |

**Firmas del equipo:**

| Integrante | Firma | Fecha |
|---|---|---|
| Yazmín Pérez Hernández | ____________ | ___/12/2026 |
| Eduardo Ezequiel Hernández Cruz | ____________ | ___/12/2026 |
| Martín Caleb Torres Olvera | ____________ | ___/12/2026 |
| César Alejandro Soto García | ____________ | ___/12/2026 |
| Ángel Misael Vargas Méndez | ____________ | ___/12/2026 |
| Emir Sebastián Martínez Zamora | ____________ | ___/12/2026 |