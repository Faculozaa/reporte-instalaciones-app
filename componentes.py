"""Piezas visuales de la app: encabezado, tira de cifras, secciones, gráficos y formato de tablas.

Identidad (23/11): un "parte de producción". Letra Archivo (ancha para titulares y cifras), tinta azul petróleo
sacada del turquesa de Mundo, secciones separadas por líneas finas en vez de tarjetas.
"""
import json
from html import escape

import altair as alt
import pandas as pd
import streamlit as st

MAXIMO_BARRAS = 15
LETRA = "Archivo"

# Mismos colores que .streamlit/config.toml: el HTML propio y los gráficos no siguen el tema solos.
PALETA = {
    "light": {"tinta": "#102A33", "suave": "#56686F", "linea": "#D5DFE2", "fondo": "#FFFFFF",
              # El turquesa de la marca (#00A9B7) no llega a 3:1 sobre blanco: en claro las barras van más oscuras.
              "barras": "#0096A3", "ok": "#1E7F4F"},
    "dark": {"tinta": "#E3ECEE", "suave": "#93A7AD", "linea": "#24393F", "fondo": "#0E1D22",
             "barras": "#00A9B7", "ok": "#4CC38A"},
}

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre",
         "noviembre", "diciembre"]


def colores():
    return PALETA["dark" if st.context.theme.type == "dark" else "light"]


def miles(numero):
    return f"{numero:,}".replace(",", ".")


def periodo_en_palabras(desde, hasta):
    """'2 al 12 de noviembre', '28 de octubre al 3 de noviembre' o '30 de diciembre de 2026 al 2 de enero de 2027'."""
    if desde.year != hasta.year:
        return f"{desde.day} de {MESES[desde.month - 1]} de {desde.year} al {hasta.day} de {MESES[hasta.month - 1]} de {hasta.year}"
    if desde.month != hasta.month:
        return f"{desde.day} de {MESES[desde.month - 1]} al {hasta.day} de {MESES[hasta.month - 1]}"
    if desde.day == hasta.day:
        return f"{desde.day} de {MESES[desde.month - 1]}"
    return f"{desde.day} al {hasta.day} de {MESES[desde.month - 1]}"


def vista_celular():
    """True si el usuario prendió "Vista para celular" en el menú lateral (por defecto, vista de PC)."""
    return st.session_state.get("vista_celular", False)


def estilos():
    """Clases de las piezas propias. Se llama una vez por recarga, antes de dibujar la página."""
    # Cada color va como light-dark(claro, oscuro): el navegador elige según el tema en el momento.
    # Antes se elegía en Python y, al cambiar de tema con la app abierta, el texto quedaba casi invisible
    # hasta que la app se volvía a dibujar (Streamlit marca color-scheme en el contenedor de la app).
    c = {clave: f'light-dark({PALETA["light"][clave]}, {PALETA["dark"][clave]})' for clave in PALETA["light"]}
    # Los gráficos (SVG de Vega) traen el color del tema con que se dibujaron, como atributo fill o stroke.
    # Una regla CSS gana sobre ese atributo: se busca cada color de la paleta y se cambia por su par.
    colores_graficos = "\n".join(
        f'.vega-embed [{atributo}="{PALETA["light"][clave]}" i], .vega-embed [{atributo}="{PALETA["dark"][clave]}" i] '
        f'{{ {atributo}:{c[clave]}; }}'
        for clave in ("tinta", "suave", "linea", "barras") for atributo in ("fill", "stroke"))
    # Vista para celular: la tira pasa a dos columnas parejas (líneas entre filas, no entre columnas),
    # titular y cifras más chicos. En la vista de PC no se aplica, aunque la pantalla sea angosta.
    reglas_celular = f"""
      .tc-titular {{ font-size:1.5rem; max-width:none; }}
      .tc-tira {{ grid-template-columns:1fr 1fr; }}
      .tc-cifra, .tc-cifra:first-child {{ border-left:0; padding:0.75rem 0.75rem 0.8rem 0; }}
      .tc-cifra:nth-child(n+3) {{ border-top:1px solid {c["linea"]}; }}
      .tc-valor {{ font-size:1.6rem; }}
      .tc-tira-secundaria .tc-valor {{ font-size:1.4rem; }}
      /* Cosas para tocar con el dedo: al menos 44 px de alto (menú, interruptor y filtros). */
      [data-testid=stSidebarNavLink] {{ min-height:44px; }}
      [data-testid=stCheckbox] label {{ min-height:44px; align-items:center; }}
      [data-testid=stMultiSelect] [role=group], [data-testid=stSelectbox] [role=group],
      [data-testid=stDateInputField], [data-testid=stTextInputRootElement] {{ min-height:44px; }}
    """ if vista_celular() else ""
    # Pestaña elegida: en claro, el turquesa de los botones (#007A85, primaryColor de config.toml). En oscuro, el de
    # los botones (#00838F) no se lee bien como texto (3,8:1); el de la marca da unos 6:1.
    pestana = (f'[data-testid=stTab][aria-selected=true], [data-testid=stTab][aria-selected=true] p '
               f'{{ color:light-dark(#007A85, {PALETA["dark"]["barras"]}); }}')
    st.html(f"""<style>
    /* Titular y títulos de sección son títulos de verdad (h1 y h2) para los lectores de pantalla, sin el estilo de Streamlit.
       Ojo: nunca escribir algo con forma de etiqueta (signos menor y mayor) dentro de este bloque: Streamlit lo borra entero. */
    h1.tc-titular, h2.tc-seccion-titulo {{ padding:0; scroll-margin-top:0; }}
    .tc-marca {{ font-family:{LETRA},sans-serif; font-stretch:112%; font-weight:700; font-size:0.95rem; color:{c["tinta"]}; }}
    .tc-titular {{ font-family:{LETRA},sans-serif; font-stretch:115%; font-weight:700; color:{c["tinta"]};
                   font-size:clamp(1.55rem, 2.6vw, 2.3rem); line-height:1.12; letter-spacing:-0.01em;
                   max-width:30ch; margin:0.4rem 0 0.55rem; }}
    .tc-bajada {{ color:{c["suave"]}; font-size:0.95rem; line-height:1.5; max-width:78ch; margin:0; overflow-wrap:anywhere; }}
    .tc-tira {{ display:grid; grid-template-columns:repeat(auto-fit, minmax(165px, 1fr));
                border-top:2px solid {c["tinta"]}; border-bottom:1px solid {c["linea"]}; margin:1.1rem 0 0.4rem; }}
    .tc-tira-secundaria {{ border-top:1px solid {c["linea"]}; margin-top:0.6rem; }}
    .tc-tira-secundaria .tc-valor {{ font-size:1.55rem; }}
    .tc-cifra {{ padding:0.85rem 1.1rem 0.95rem; border-left:1px solid {c["linea"]}; }}
    .tc-cifra:first-child {{ border-left:0; padding-left:0; }}
    .tc-valor {{ font-family:{LETRA},sans-serif; font-stretch:112%; font-weight:700; font-size:1.9rem; line-height:1.1;
                 color:{c["tinta"]}; }}
    .tc-vacia .tc-valor {{ color:{c["suave"]}; font-weight:500; }}
    .tc-nombre {{ font-weight:600; font-size:0.92rem; color:{c["tinta"]}; margin-top:0.3rem; }}
    .tc-detalle {{ font-size:0.85rem; color:{c["suave"]}; line-height:1.35; margin-top:0.15rem; }}
    .tc-seccion {{ border-top:1px solid {c["linea"]}; padding-top:0.9rem; margin-top:0.5rem; }}
    .tc-seccion-titulo {{ font-family:{LETRA},sans-serif; font-weight:650; font-size:1.08rem; color:{c["tinta"]};
                          line-height:1.6; letter-spacing:normal; margin:0; }}
    .tc-seccion-nota {{ font-size:0.88rem; color:{c["suave"]}; line-height:1.45; margin-top:0.2rem; max-width:80ch; }}
    .tc-ok {{ color:{c["tinta"]}; font-size:0.95rem; margin:0.2rem 0; }}
    {reglas_celular}
    {pestana}
    {colores_graficos}
    /* Filtros con varias opciones: Streamlit pone lo elegido en una sola fila y lo corta con puntos suspensivos
       (en una columna angosta, "Traslado de domicilio" quedaba como "…"). Ahora baja de renglón y se lee entero. */
    [data-testid=stMultiSelect] [role=group] {{ height:auto; max-height:none; }}
    [data-testid=stMultiSelectTagsContainer] {{ flex-wrap:wrap; overflow:visible; height:auto; min-width:0;
                                               row-gap:0.25rem; }}
    [data-testid=stMultiSelectTagsContainer] [data-tag] {{ max-width:100%; height:auto; min-height:1.75rem; }}
    [data-testid=stMultiSelectTagsContainer] [data-tag] span[title] {{ white-space:normal; overflow:visible;
                                                                      text-overflow:clip; line-height:1.25; }}
    .tc-ok b {{ color:{c["ok"]}; font-weight:700; margin-right:0.35rem; }}
    /* El traductor no muestra nada: sin esto, su lugar vacío corre la página 16 px para abajo. */
    [data-testid=stElementContainer]:has(.tc-traductor) {{ display:none; }}
    </style>""")
    traducir_streamlit()


# Textos fijos de Streamlit que vienen en inglés (Streamlit no trae opción de idioma).
# Se cambian solo si el texto es exactamente este: los datos de la app no se tocan.
TEXTOS_STREAMLIT = {
    # Cargador de archivos
    "Upload": "Subir", "Add files": "Agregar archivos", "file upload": "Subir archivo",
    "Drag and drop a file here": "Arrastrá un archivo acá", "Drag and drop files here": "Arrastrá los archivos acá",
    # Filtros y fechas
    "Select all": "Elegir todos", "Clear all": "Borrar todo", "Clear": "Borrar", "No results": "Sin resultados",
    "Choose an option": "Elegí una opción", "Choose date range": "Elegir fechas", "Open": "Abrir",
    "Next month": "Mes siguiente", "Previous month": "Mes anterior", "Dismiss": "Cerrar",
    # Botones de gráficos y tablas
    "Show data": "Ver datos", "Show chart": "Ver gráfico", "Download as PNG": "Descargar como imagen",
    "Download as CSV": "Descargar como CSV", "Fullscreen": "Pantalla completa",
    "Close fullscreen": "Salir de pantalla completa", "Exit fullscreen": "Salir de pantalla completa",
    "Show/hide columns": "Mostrar u ocultar columnas", "Search": "Buscar",
    # Menús
    "Skip to main content": "Saltar al contenido", "Expand sidebar": "Abrir menú", "Collapse sidebar": "Cerrar menú",
    "Sidebar": "Menú lateral", "App pages": "Páginas", "Main menu": "Menú", "Theme": "Tema",
    "System": "Automático", "Light": "Claro", "Dark": "Oscuro",
    "Rerun": "Volver a cargar", "Clear cache": "Borrar caché", "Print": "Imprimir", "Record screen": "Grabar pantalla",
}
# Textos que llevan un dato adentro: (patrón, reemplazo). $1 es la parte que se copia tal cual.
PATRONES_STREAMLIT = [
    (r"^(\d+(?:\.\d+)?)MB per file$", "Hasta $1 MB por archivo"),
    (r"^Help for (.+)$", "Ayuda: $1"),
    (r"^Choose date range, (.+)$", "Elegir fechas, $1"),
    (r"^day, (.+)$", "día, $1"), (r"^month, (.+)$", "mes, $1"), (r"^year, (.+)$", "año, $1"),
    (r"^(.+) start date$", "$1, desde"), (r"^(.+) end date$", "$1, hasta"),
    (r"^(\d+) options? available\.$", "$1 opciones disponibles."),
    (r"^(.+) files are not allowed\.$", "Ese archivo no es un Excel (.xlsx). Subí el archivo en Excel."),
    (r"^File must be (.+) or smaller\.$", "El archivo tiene que pesar $1 o menos."),
]

# Corre en el navegador: cambia los textos al aparecer (también los carteles que salen al pasar el mouse)
# y marca la página en castellano para los lectores de pantalla.
_TRADUCTOR = """<div class="tc-traductor"></div><script>
(() => {
  if (window.tcTraductor) return;
  window.tcTraductor = true;
  const fijos = FIJOS;
  const patrones = PATRONES.map(([p, r]) => [new RegExp(p), r]);
  const atributos = ["aria-label", "title", "placeholder"];
  const traducir = (texto) => {
    const limpio = (texto || "").trim();
    if (!limpio) return null;
    if (fijos[limpio]) return texto.replace(limpio, fijos[limpio]);
    for (const [p, r] of patrones) if (p.test(limpio)) return texto.replace(limpio, limpio.replace(p, r));
    return null;
  };
  const repasar = () => {
    const textos = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let n = textos.nextNode(); n; n = textos.nextNode()) {
      if (n.parentElement && n.parentElement.closest("script, style")) continue;
      const nuevo = traducir(n.nodeValue);
      if (nuevo) n.nodeValue = nuevo;
    }
    document.querySelectorAll("[aria-label],[title],[placeholder]").forEach((e) => atributos.forEach((a) => {
      const nuevo = traducir(e.getAttribute(a));
      if (nuevo) e.setAttribute(a, nuevo);
    }));
    document.documentElement.lang = "es";
  };
  let pendiente = false;
  new MutationObserver(() => {
    if (pendiente) return;
    pendiente = true;
    requestAnimationFrame(() => { pendiente = false; repasar(); });
  }).observe(document.body, {subtree: true, childList: true, characterData: true,
                             attributes: true, attributeFilter: atributos});
  repasar();
})();
</script>"""


def traducir_streamlit():
    st.html(_TRADUCTOR.replace("FIJOS", json.dumps(TEXTOS_STREAMLIT))
            .replace("PATRONES", json.dumps(PATRONES_STREAMLIT)), unsafe_allow_javascript=True)


def encabezado(titular, bajada=None):
    """Nombre de la app, titular en frase y, si hace falta, una bajada corta."""
    st.html(
        '<div class="tc-marca">Operaciones Telconet</div>'
        f'<h1 class="tc-titular">{escape(titular)}</h1>'
        + (f'<p class="tc-bajada">{escape(bajada)}</p>' if bajada else "")
    )


def tira(cifras, principal=True):
    """Fila de cifras separadas por líneas finas. cifras: (nombre, valor, detalle); valor None = sin dato.
    La principal (arriba de la página) lleva la línea gruesa; las de adentro de una pestaña, una fina."""
    piezas = []
    for nombre, valor, detalle in cifras:
        piezas.append(
            f'<div class="tc-cifra{" tc-vacia" if valor is None else ""}">'
            f'<div class="tc-valor">{"—" if valor is None else escape(str(valor))}</div>'
            f'<div class="tc-nombre">{escape(nombre)}</div>'
            f'<div class="tc-detalle">{escape(detalle)}</div></div>'
        )
    clase = "tc-tira" if principal else "tc-tira tc-tira-secundaria"
    st.html(f'<div class="{clase}">{"".join(piezas)}</div>')


def seccion(titulo, nota=None):
    st.html(
        f'<div class="tc-seccion"><h2 class="tc-seccion-titulo">{escape(titulo)}</h2>'
        + (f'<div class="tc-seccion-nota">{escape(nota)}</div>' if nota else "")
        + "</div>"
    )


def linea_ok(texto):
    """Confirmación en una línea: el tilde lleva el color, el texto queda en tinta."""
    st.html(f'<div class="tc-ok"><b>✓</b>{escape(texto)}</div>')


DIAS_SEMANA = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
# Vega escribe los miles con coma (2,511); en Chile se usa punto (2.511).
PUNTO_DE_MILES = "replace(datum.label, /,/g, '.')"


def _estilo(grafico, descripcion):
    c = colores()
    return (
        grafico.properties(description=descripcion)  # lo leen los lectores de pantalla
        .configure(font=LETRA)
        .configure_axis(labelFontSize=12, labelColor=c["suave"], gridColor=c["linea"], domain=False, ticks=False,
                        titleFontSize=12)
        .configure_view(strokeWidth=0)
    )


def _con_signo(numero):
    return ("+" if numero >= 0 else "−") + miles(abs(numero))


def grafico_por_dia(serie, medida):
    """Columnas por día: todos los días del período (los que no tuvieron cierres en 0), pico marcado y promedio.

    Al pasar el mouse o tocar un día, ese día queda resaltado y el resto se atenúa. La zona que reacciona es la
    franja entera del día (no solo la columna), así también se puede tocar un día con muy pocas tareas.
    """
    dias = pd.date_range(serie.index.min(), serie.index.max(), freq="D")
    datos = serie.reindex(dias, fill_value=0).rename_axis("fecha").reset_index(name=medida)
    promedio = round(serie.mean())
    datos["Día"] = datos["fecha"].dt.strftime("%d-%m")
    datos["Fecha"] = [f"{DIAS_SEMANA[f.weekday()].capitalize()} {f:%d-%m-%Y}" for f in datos["fecha"]]
    datos["Valor"] = datos[medida].map(miles)
    datos["Diferencia"] = (datos[medida] - promedio).map(_con_signo)
    datos["tope"] = max(int(datos[medida].max()), 1) * 1.1
    c = colores()

    encima = alt.selection_point(on="pointerover", clear="pointerout", fields=["Día"], empty=True)
    x = alt.X("Día:O", sort=None, title=None, axis=alt.Axis(labelAngle=0))
    eje_y = alt.Axis(tickCount=5, labelExpr=PUNTO_DE_MILES)
    y = alt.Y(f"{medida}:Q", title=None, axis=eje_y)
    ayuda = [alt.Tooltip("Fecha:N"), alt.Tooltip("Valor:N", title=medida),
             alt.Tooltip("Diferencia:N", title="Contra el promedio")]

    zona = alt.Chart(datos).mark_bar(opacity=0).encode(
        x=x, y=alt.Y("tope:Q", title=None, axis=eje_y), tooltip=ayuda
    ).add_params(encima)
    columnas = alt.Chart(datos).mark_bar(
        color=c["barras"], size=24, cornerRadiusTopLeft=4, cornerRadiusTopRight=4,
    ).encode(x=x, y=y, opacity=alt.condition(encima, alt.value(1), alt.value(0.35)), tooltip=ayuda)
    pico = alt.Chart(datos.nlargest(1, medida)).mark_text(dy=-9, fontWeight="bold", fontSize=12, color=c["tinta"]).encode(
        x=x, y=y, text="Valor:N"
    )
    # Línea de referencia (no es grilla): punteada para que se lea como "nivel promedio", no como un dato más.
    linea = alt.Chart(pd.DataFrame({"Promedio": [promedio]})).mark_rule(
        color=c["suave"], strokeWidth=1, strokeDash=[4, 3]
    ).encode(y="Promedio:Q")
    descripcion = f"Columnas de {medida.lower()} por día; promedio {promedio} por día; máximo {datos[medida].max()}."
    alto = 220 if vista_celular() else 300
    return _estilo((zona + columnas + linea + pico).properties(height=alto), descripcion)


def grafico_ranking(tabla, categoria, medida, titulo_medida):
    """Barras horizontales de mayor a menor (las primeras MAXIMO_BARRAS), con el valor en la punta.

    Como cada barra lleva su número, no hace falta eje ni grilla abajo: sería repetir lo mismo.
    """
    c = colores()
    datos = tabla.nlargest(MAXIMO_BARRAS, medida).copy()
    datos["Valor"] = datos[medida].map(miles)
    # 15 % de aire a la derecha para que el número de la barra más larga no se corte en pantallas angostas.
    tope = max(float(datos[medida].max()), 1) * 1.15
    datos["tope"] = tope

    encima = alt.selection_point(on="pointerover", clear="pointerout", fields=[categoria], empty=True)
    # Orden explícito (de mayor a menor): con la capa invisible de largo fijo, sort="-x" ya no ordena bien.
    orden = datos[categoria].astype(str).tolist()
    y = alt.Y(f"{categoria}:N", sort=orden, title=None, axis=alt.Axis(labelLimit=170, labelColor=c["tinta"]))
    escala = alt.Scale(domain=[0, tope], nice=False)
    x = alt.X(f"{medida}:Q", title=None, axis=None, scale=escala)
    ayuda = [alt.Tooltip(f"{categoria}:N"), alt.Tooltip("Valor:N", title=titulo_medida)]

    # La fila entera reacciona al mouse o al dedo, no solo la barra.
    zona = alt.Chart(datos).mark_bar(opacity=0, size=30).encode(
        x=alt.X("tope:Q", axis=None, scale=escala), y=y, tooltip=ayuda
    ).add_params(encima)
    barras = alt.Chart(datos).mark_bar(
        color=c["barras"], size=20, cornerRadiusTopRight=4, cornerRadiusBottomRight=4,
    ).encode(x=x, y=y, opacity=alt.condition(encima, alt.value(1), alt.value(0.35)), tooltip=ayuda)
    valores = alt.Chart(datos).mark_text(align="left", dx=6, fontSize=12, color=c["tinta"]).encode(
        x=x, y=y, text="Valor:N"
    )
    descripcion = f"Barras de {titulo_medida.lower()} por {categoria}, de mayor a menor."
    return _estilo((zona + barras + valores).properties(height=32 * len(datos) + 8), descripcion)


# Nombres para mostrar en pantalla. El Excel descargado mantiene los nombres de columna acordados con el papá.
ETIQUETAS = {
    "Fecha cierre": "Fecha de cierre",
    "Cod OF": "Oferta (OF)",
    "MTA": "Tarea (MTA)",
    "MTA adi": "Tarea adicional",
    "Tipo tarea": "Tipo de tarea",
    "Motivo": "Motivo",
    "Técnico": "Técnico",
    "Técnico adi": "Técnico adicional",
    "CT específico": "Centro técnico",
    "Deco adi": "Decos adicionales",
    "Router": "Routers",
    "APK": "APK",
    "OF": "Órdenes (OF)",
    "Tareas": "Tareas",
    "Nombre Tecnico": "Técnico",
    "CT General": "Centro técnico",
    "CT Original": "CT original",
    "Tecnico ID": "ID",
    "Estado inicio": "Inicio de labores",
    # Técnicos: las columnas del CRM son de un solo día (el del archivo); "del día" lo distingue del período.
    "Cantidad tareas cerradas": "Tareas del día",
    "Instalaciones": "Instalaciones del día",
    "SSTT": "Servicio técnico del día",
    "PV": "PV del día",
    "Ultima fecha/hora cierre": "Último cierre",
}

# Ayuda que aparece al pasar el mouse por el encabezado de la columna.
AYUDAS = {
    "Tareas del período": "Altas, altas adicionales, traslados y cambios de plan cerrados en el período del archivo, "
                          "sin servicio técnico. Es el mismo conteo de Reportes.",
    "SSTT": "Visitas de servicio técnico (SSTT, por falla del servicio). No entran en el reporte.",
    "PV": "Así viene del CRM.",
}

COLUMNAS_NUMERICAS = {"Deco adi", "Router", "APK", "OF", "Tareas", "Tareas del período", "Cantidad tareas cerradas",
                      "Instalaciones", "SSTT", "PV"}
COLUMNAS_FECHA_HORA = {"Ultima fecha/hora cierre"}

# Ancho en píxeles de las columnas de texto largo, para que no se corten.
ANCHOS = {"Fecha cierre": 115, "CT General": 115, "CT Original": 135, "Tecnico ID": 70, "Cod OF": 135, "MTA": 135, "Tipo tarea": 190, "Motivo": 230, "Técnico": 250, "Técnico adi": 200, "MTA adi": 150,
          "Nombre Tecnico": 250, "Correo": 280, "Ultima fecha/hora cierre": 140}


def tabla(datos, alto=None):
    """Tabla sin números de fila, con encabezados en español, fechas dd-mm-aaaa y celdas vacías en blanco."""
    vista = datos.copy()
    if alto and vista_celular():
        alto = min(alto, 380)  # en el celular, tablas más bajas para no tener que deslizar tanto
    config = {}
    for col in vista.columns:
        etiqueta, ayuda = ETIQUETAS.get(col, col), AYUDAS.get(col)
        if col == "Fecha cierre":
            vista[col] = pd.to_datetime(vista[col])
            config[col] = st.column_config.DateColumn(etiqueta, format="DD-MM-YYYY", width=ANCHOS.get(col), help=ayuda)
        elif col in COLUMNAS_FECHA_HORA:
            config[col] = st.column_config.DatetimeColumn(etiqueta, format="DD-MM-YYYY HH:mm", width=ANCHOS.get(col),
                                                          help=ayuda)
        elif col in COLUMNAS_NUMERICAS:
            config[col] = st.column_config.NumberColumn(etiqueta, format="localized", help=ayuda)
        else:
            if not pd.api.types.is_numeric_dtype(vista[col]):
                vista[col] = vista[col].astype(object).where(vista[col].notna(), "")
            config[col] = st.column_config.Column(etiqueta, width=ANCHOS.get(col), help=ayuda)
    st.dataframe(vista, hide_index=True, width="stretch", column_config=config, **({"height": alto} if alto else {}))
