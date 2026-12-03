# Product

<!-- impeccable:product-schema 1 -->

<!-- Los títulos de sección quedan en inglés porque las herramientas de impeccable los buscan así. El contenido va en castellano. -->

## Platform

web

## Users

- **Gerente de Operaciones de Telconet** (administrador): empresa contratista de instalaciones para Mundo, una empresa chilena de telecomunicaciones para hogares. Sube los Excel que le llegan del CRM de Mundo y revisa la producción de su equipo de técnicos. Viene de Excel; no es usuario técnico.
- **Equipo de operaciones** (lectores): personas que entran a mirar los reportes, los técnicos y el historial. No suben archivos ni ven lo que es solo del administrador.

Se usa sobre todo desde una PC con Windows y a veces desde el celular.

## Product Purpose

Convertir los Excel del CRM de Mundo en un reporte de instalaciones que se pueda controlar: cuántas tareas se cerraron, de qué tipo, por qué técnico y qué día, con los equipos instalados (decos adicionales, routers, APK). El objetivo es controlar la producción y cuadrar contra los archivos de origen. Más adelante, la app va a calcular el pago por producción (puntos) de los técnicos.

Éxito: el gerente ve en segundos cuánto se produjo en el período y confía en el número, porque la app muestra cómo cuadra contra los archivos fuente.

## Positioning

Reemplaza el armado manual en Excel. La app aplica las reglas de negocio acordadas con el gerente (qué tareas cuentan, cómo se cuentan los decos, los routers y las APK) y siempre deja ver la diferencia contra el archivo de origen en vez de esconderla.

## Operating Context

- Entradas: el archivo de actividad y técnicos del CRM (obligatorio) y los archivos opcionales de Materiales y APK, que llegan por correo de a un día. Las hojas se buscan por sus columnas, porque los nombres de las pestañas cambian entre exportaciones.
- Páginas: Reportes (cifras, resumen por día, detalle por orden con cuadre, tabla dinámica con filtros), Técnicos e Historial de archivos guardados.
- Inicio de sesión con roles (administrador y lectores). El correo de la empresa es de un servidor propio.
- Las descargas son Excel con los nombres de columna acordados con el gerente.

## Capabilities and Constraints

- Hecha en Streamlit (Python), publicada en Streamlit Cloud, con base Postgres en la nube para el historial. Más adelante se va a mudar de hosting.
- El repositorio es público: nunca datos reales, nombres de técnicos ni claves.
- Todo el texto está en castellano rioplatense; los textos fijos de Streamlit se traducen.
- Vista de PC por defecto; la "Vista para celular" se elige en el menú lateral o con `?vista=celular`.
- Sin decidir: el sistema de puntos para el pago, cómo se cuentan los decos en los traslados y el detalle de los "Servicios Conexos".

## Brand Commitments

- Nombre visible: "Operaciones Telconet".
- El turquesa de Mundo (#00A9B7) es el único color de acento. Los otros colores del logo no se usan en la interfaz.
- Voz: castellano rioplatense, simple y directo. Los avisos dicen qué pasó y qué hacer. Sin emojis decorativos.

## Evidence on Hand

- Los archivos reales del gerente no están en el repositorio y no se suben nunca. Las pruebas se hacen con esos archivos, en la compu.
- No hay testimonios, métricas públicas ni casos para mostrar, y no se tienen que inventar.

## Product Principles

1. **El número primero.** Cada pantalla responde una sola pregunta y abre con la cifra que la responde.
2. **Siempre cuadrar.** Todo total se puede comparar contra el archivo fuente, y lo que no cruza se muestra con su lista.
3. **Vacío no es cero.** Un dato que falta se ve distinto de un 0.
4. **Es plata de verdad.** Lo que alimenta el pago a técnicos se valida número por número antes de mostrarlo.
5. **Sin jerga.** Lo tiene que entender alguien que viene de Excel.

## Accessibility & Inclusion

- Contraste WCAG AA en modo claro y oscuro (texto 4,5:1; barras y bordes que comunican algo, 3:1).
- No depender solo del color: cada estado lleva texto o un símbolo.
- En la vista para celular, todo lo que se toca mide al menos 44 px de alto.
- Títulos de verdad (h1 y h2) para lectores de pantalla y página declarada en castellano.
