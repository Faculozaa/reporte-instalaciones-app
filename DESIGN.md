---
name: Operaciones Telconet
description: Parte de producción de instalaciones, para leer los números y decidir.
colors:
  accion: "#007A85"
  accion-oscuro: "#00838F"
  turquesa-marca: "#00A9B7"
  barras: "#0096A3"
  tinta: "#102A33"
  tinta-suave: "#56686F"
  linea: "#D5DFE2"
  fondo: "#FFFFFF"
  fondo-secundario: "#EEF3F4"
  correcto: "#1E7F4F"
  noche-fondo: "#0E1D22"
  noche-fondo-secundario: "#15282E"
  noche-tinta: "#E3ECEE"
  noche-tinta-suave: "#93A7AD"
  noche-linea: "#24393F"
  noche-correcto: "#4CC38A"
typography:
  display:
    fontFamily: "Archivo, sans-serif"
    fontSize: "clamp(1.55rem, 2.6vw, 2.3rem)"
    fontWeight: 700
    lineHeight: 1.12
    letterSpacing: "-0.01em"
    fontVariation: "'wdth' 115"
  headline:
    fontFamily: "Archivo, sans-serif"
    fontSize: "1.9rem"
    fontWeight: 700
    lineHeight: 1.1
    fontVariation: "'wdth' 112"
  title:
    fontFamily: "Archivo, sans-serif"
    fontSize: "1.08rem"
    fontWeight: 650
    lineHeight: 1.6
  body:
    fontFamily: "Archivo, sans-serif"
    fontSize: "0.95rem"
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "Archivo, sans-serif"
    fontSize: "0.92rem"
    fontWeight: 600
    lineHeight: 1.35
rounded:
  sm: "4px"
  md: "0.3rem"
spacing:
  xs: "0.2rem"
  sm: "0.5rem"
  md: "0.9rem"
  lg: "1.1rem"
components:
  button-primary:
    backgroundColor: "{colors.accion}"
    textColor: "{colors.fondo}"
    rounded: "{rounded.md}"
  button-primary-dark:
    backgroundColor: "{colors.accion-oscuro}"
    textColor: "{colors.fondo}"
    rounded: "{rounded.md}"
  cifra:
    textColor: "{colors.tinta}"
    typography: "{typography.headline}"
    padding: "0.85rem 1.1rem 0.95rem"
  tabla-encabezado:
    backgroundColor: "{colors.fondo-secundario}"
    textColor: "{colors.tinta}"
  barra-grafico:
    backgroundColor: "{colors.barras}"
    rounded: "{rounded.sm}"
    width: "24px"
---

# Design System: Operaciones Telconet

<!-- Los títulos de sección quedan en inglés porque las herramientas de impeccable los buscan así. El contenido va en castellano. -->

## Overview

**Creative North Star: "El parte de producción"**

Cada página se lee como el parte que escribe un gerente de operaciones: primero una frase con el número que importa ("Del 2 al 12 de noviembre se cerraron 2.511 tareas"), después una tira de cifras y recién después el detalle. El diseño acompaña a los números y no compite con ellos. Es sobrio, denso sin amontonar y corporativo, y los detalles se cuidan con precisión: letra ancha en las cifras, líneas finas y un solo acento.

La tinta no es negra ni gris: es un azul petróleo sacado del turquesa de Mundo, y el modo oscuro es "petróleo de noche", no negro genérico. No hay tarjetas con sombra ni recuadros iguales repetidos. Las secciones se separan con aire y líneas finas.

**Key Characteristics:**
- Titular en frase, con la cifra principal adentro.
- Tira de cifras con una línea gruesa arriba y líneas finas entre cifras.
- Un solo color de acento, el turquesa, y casi todo lo demás neutro.
- Plano: sin sombras, sin degradados, sin 3D.
- Castellano rioplatense en todo, incluidos los textos fijos de Streamlit.

## Colors

Neutros fríos teñidos de petróleo, con un solo acento turquesa usado poco.

### Primary
- **Turquesa de acción** (#007A85): botón principal, pestaña elegida y anillo de foco en modo claro. Es el turquesa de la marca oscurecido para que el texto blanco encima se lea (4,5:1 o más).
- **Turquesa de acción nocturno** (#00838F): botón principal en modo oscuro, con texto blanco a 4,52:1.
- **Turquesa Mundo** (#00A9B7): el color de la marca. En modo oscuro va en las barras de los gráficos y en el texto de la pestaña elegida (unos 6:1). Sobre blanco no llega a 3:1, así que en modo claro no se usa como relleno de datos.
- **Turquesa de datos** (#0096A3): barras de los gráficos en modo claro (3,56:1 sobre blanco).

### Neutral
- **Tinta petróleo** (#102A33): texto principal, titulares, cifras y la línea gruesa de la tira, en modo claro.
- **Tinta suave** (#56686F): bajadas, notas, detalles y cifras sin dato.
- **Línea** (#D5DFE2): separadores, bordes de tablas y campos.
- **Fondo** (#FFFFFF) y **fondo secundario** (#EEF3F4): página, menú lateral y encabezado de tablas.
- **Noche** (#0E1D22 fondo, #15282E secundario, #E3ECEE tinta, #93A7AD tinta suave, #24393F línea): los mismos roles en modo oscuro.

### Estados
- **Correcto** (#1E7F4F claro, #4CC38A oscuro): solo para confirmar que algo cuadra, siempre con un tilde y texto al lado.
- El rojo y el ámbar son los de los avisos de Streamlit (error y advertencia). No hay otros colores de estado.

### Named Rules
**La Regla del Acento Único.** El turquesa aparece en el botón principal, la pestaña elegida y la serie de datos que importa. Ningún otro color decora. Los colores del logo de Mundo (amarillo, naranja, magenta, celeste) no entran en la interfaz.

**La Regla del Color con Significado.** Verde, rojo o ámbar solo marcan un estado o una diferencia, y nunca solos: siempre van con texto o un símbolo. Si un color no comunica nada, es gris.

**La Regla de las Dos Paletas.** Cada color tiene su valor para modo claro y para modo oscuro, y los de `PALETA` (`componentes.py`) tienen que coincidir con `.streamlit/config.toml`.

## Typography

**Display Font:** Archivo, versión ancha (eje de ancho entre 112 % y 115 %), con sans-serif de reemplazo.
**Body Font:** Archivo, ancho normal, con sans-serif de reemplazo.

**Character:** una sola familia argentina (Omnibus-Type) con dos registros. La versión ancha y pesada le da cuerpo de titular de diario a las frases y a las cifras, y el ancho normal mantiene el texto liviano.

### Hierarchy
- **Display** (700, clamp de 1,55 a 2,3 rem, interlineado 1,12): el titular en frase de cada página, un h1, de 30 caracteres de ancho como máximo. En la vista para celular, 1,5 rem.
- **Headline** (700, 1,9 rem, interlineado 1,1): las cifras de la tira; 1,55 rem en la tira secundaria y 1,6 rem en celular.
- **Title** (650, 1,08 rem): títulos de sección (h2), sin mayúsculas.
- **Body** (400, 0,95 rem, interlineado 1,5): bajadas, de 78 caracteres de ancho como máximo. Las notas de sección van en 0,88 rem.
- **Label** (600, 0,92 rem): nombre de cada cifra. El detalle debajo, en 0,85 rem y tinta suave.

### Named Rules
**La Regla de las Minúsculas.** Nada de etiquetas en MAYÚSCULAS ni de datos separados por " · ". Las etiquetas se escriben como frases cortas, con comas.

**La Regla del Miles con Punto.** Los números van con punto de miles (2.511) en las cifras, los ejes, las etiquetas y las tablas.

## Layout

Diseño ancho de Streamlit con el menú lateral de páginas (Reportes, Técnicos, Historial). Cada página sigue el mismo orden: el nombre de la app chico, el titular en frase, la bajada, la tira de cifras y, debajo, las pestañas o el detalle. Primero entre 2 y 5 cifras clave, después la tabla. Las secciones se separan con una línea fina arriba y 0,9 rem de aire, sin recuadros.

La tira de cifras es una grilla de columnas de 165 px como mínimo que se reparten el ancho. En la vista para celular pasa a dos columnas parejas, con líneas entre filas en lugar de entre columnas. La vista para celular se elige a mano (interruptor o `?vista=celular`): la vista de PC no se adapta sola a pantallas angostas.

Gráfico y tabla van lado a lado en la tabla dinámica; agrupado por fecha, el gráfico va arriba a todo el ancho. Los filtros van en una sola fila en PC y en dos filas en celular.

## Elevation & Depth

Plano. No hay sombras en ningún lugar: la profundidad sale del fondo secundario (#EEF3F4) del menú lateral y del encabezado de las tablas, y de las líneas. La única línea con peso es la de 2 px en tinta que abre la tira de cifras principal.

### Named Rules
**La Regla de Plano por Defecto.** Si algo necesita separarse, se le da aire o una línea fina, nunca una sombra ni una caja con fondo de color.

## Shapes

Esquinas apenas redondeadas (0,3 rem) en botones, campos y el desplegable de carga. Las barras de los gráficos llevan puntas de 4 px. Bordes de 1 px en el color de línea.

## Components

### Buttons
- **Shape:** esquinas apenas redondeadas (0,3 rem).
- **Primary:** turquesa de acción con texto blanco. Uno solo por pantalla, para la acción principal (por ejemplo "Usar estos archivos").
- **Secondary:** el botón estándar de Streamlit, con borde fino. Las descargas dicen siempre "Descargar en Excel".
- **Focus:** el anillo turquesa de Streamlit.

### Tira de cifras (componente propio)
- Cada cifra tiene un número grande (headline), un nombre (label) y un detalle en tinta suave.
- Si falta el dato, el número es "—" en tinta suave y el detalle dice "sin archivo": vacío no es cero.
- La tira principal abre con la línea de 2 px en tinta; la secundaria, dentro de las pestañas, con una línea fina.

### Tablas
- Siempre a través de `tabla()`: sin números de fila, encabezados en castellano, fechas dd-mm-aaaa, celdas vacías en blanco (nunca "None"), números alineados y anchos fijos para el texto largo.
- Encabezado en fondo secundario. Sin colores de fondo por fila, salvo para marcar algo puntual.

### Gráficos (Altair)
- Columnas de 24 px y barras horizontales de 20 px, puntas de 4 px, un solo color (el turquesa de datos), grilla tenue, sin bordes de eje.
- Etiquetas selectivas: solo el pico en las columnas y el valor en la punta en el ranking (15 barras como máximo, de mayor a menor).
- El eje por día cubre todos los días del período, con 0 en los días sin cierres. La línea de promedio va punteada y se explica en el subtítulo.
- Toda la franja del día (o la fila del ranking) responde al mouse o al dedo: resalta lo elegido y atenúa el resto. El recuadro emergente muestra el día de la semana, el valor y la diferencia contra el promedio. Debajo del gráfico por día hay una tabla con los mismos números.

### Inputs / Fields
- **Style:** los de Streamlit, con borde fino y esquinas de 0,3 rem. Los filtros múltiples dicen "Todos" cuando no hay nada elegido.
- **Vista para celular:** 44 px de alto como mínimo.

### Navigation
- Menú lateral de Streamlit con tres páginas e íconos de Material. La página activa va sobre el fondo secundario. En celular queda detrás del ícono » arriba a la izquierda.
- Pestañas dentro de Reportes (Resumen, Detalle por orden, Tabla dinámica): la elegida va en turquesa, #00A9B7 en modo oscuro.

### Cuadre contra los archivos fuente (componente propio)
- Si todo cruza, una línea con un tilde verde y el total ("61 APK de 61").
- Si no cruza, el aviso amarillo de Streamlit con cuántas filas quedan afuera y la lista.

## Do's and Don'ts

### Do:
- **Do** abrir cada página con una frase que contenga la cifra principal.
- **Do** usar el turquesa de datos (#0096A3) para las barras en modo claro y el turquesa Mundo (#00A9B7) en oscuro.
- **Do** mostrar "—" con "sin archivo" cuando falta un dato, nunca un 0.
- **Do** escribir los colores para los dos modos y revisar los dos antes de publicar.
- **Do** medir el contraste: 4,5:1 para texto y 3:1 para barras y bordes que comunican algo.

### Don't:
- **Don't** usar sombras, degradados, 3D ni gráficos de torta con muchas porciones.
- **Don't** usar los colores del logo de Mundo (amarillo, naranja, magenta, celeste) en la interfaz.
- **Don't** escribir etiquetas en MAYÚSCULAS ni separar datos con " · ".
- **Don't** usar emojis decorativos.
- **Don't** pintar el fondo de filas enteras de una tabla sin un motivo puntual.
- **Don't** escribir nada con forma de etiqueta HTML (signo menor seguido de letras o barra) dentro del bloque de estilos de `estilos()`: Streamlit borra el bloque entero sin avisar.
