
import flet as ft

# ============================================================
# IMPORTAR VISTAS
# ============================================================

from src.app.views.dashboard import dashboard as dashboard_view
from src.app.views.sales import sales_view
from src.app.views.orders import orders_view
from src.app.views.calendar import calendar_view
from src.app.views.clients import clients_view
from src.app.views.products import products_view
from src.app.views.settings import settings_view, load_preferences


# ============================================================
# HOME
# ============================================================

def home_view(page: ft.Page):

    # ========================================================
    # CONFIGURACIÓN VISUAL
    # ========================================================

    COLOR_PRIMARY = "#A64D79"

    sidebar_collapsed = False

    preferences = load_preferences()
    current_theme = preferences.get("theme", "light")

    def get_theme_colors(theme):

        if theme == "dark":
            return {
                "background": "#15151D",
                "sidebar": "#20202A",
                "active": "#493044",
                "text": "#F5F5F7",
                "secondary": "#AAAAAF",
                "border": "#353541",
                "card": "#242430",
            }

        return {
            "background": "#F5F6FA",
            "sidebar": "#FFFFFF",
            "active": "#FCE4F3",
            "text": "#454545",
            "secondary": "#888888",
            "border": "#EEEEEE",
            "card": "#FFFFFF",
        }

    colors = get_theme_colors(current_theme)

    COLOR_ACTIVE = colors["active"]
    COLOR_BACKGROUND = colors["background"]
    COLOR_SIDEBAR = colors["sidebar"]
    COLOR_TEXT = colors["text"]
    COLOR_SECONDARY = colors["secondary"]
    COLOR_BORDER = colors["border"]

    page.theme_mode = (
        ft.ThemeMode.DARK
        if current_theme == "dark"
        else ft.ThemeMode.LIGHT
    )

    # ========================================================
    # CONTENIDO PRINCIPAL
    # ========================================================

    contenido = ft.Container(
        expand=True,
        padding=25,
    )

    # ========================================================
    # VISTAS PROVISIONALES
    # ========================================================

    def vista_provisional(titulo, descripcion, icono):

        return ft.Container(
            expand=True,
            padding=30,
            bgcolor=colors["card"],
            border_radius=15,

            content=ft.Column(
                [
                    ft.Icon(
                        icono,
                        size=55,
                        color=COLOR_PRIMARY,
                    ),

                    ft.Text(
                        titulo,
                        size=28,
                        weight=ft.FontWeight.BOLD,
                        color=COLOR_TEXT,
                    ),

                    ft.Text(
                        descripcion,
                        size=15,
                        color=COLOR_SECONDARY,
                    ),

                    ft.Container(height=15),

                    ft.Text(
                        "Este módulo estará disponible próximamente.",
                        size=14,
                        color=COLOR_PRIMARY,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=12,
            ),
        )

    # ========================================================
    # SECCIONES
    # ========================================================

    secciones = {
        "home": dashboard_view,
        "ventas": sales_view,
        "pedidos": orders_view,
        "clientes": clients_view,
        "productos": products_view,
        "calendario": calendar_view,
        "configuracion": lambda p: settings_view(p, apply_theme),
    }

    # ========================================================
    # ELEMENTOS DEL SIDEBAR
    # ========================================================

    opciones_sidebar = {}
    etiquetas_sidebar = {}

    seccion_actual = {"value": "home"}

    # ========================================================
    # CAMBIAR SECCIÓN
    # ========================================================

    def cambiar_seccion(e):

        seccion = e.control.data

        if seccion not in secciones:
            return

        seccion_actual["value"] = seccion

        contenido.content = secciones[seccion](page)

        for nombre, opcion in opciones_sidebar.items():

            if nombre == seccion:
                opcion.bgcolor = COLOR_ACTIVE
            else:
                opcion.bgcolor = COLOR_SIDEBAR

        page.update()

    # ========================================================
    # CREAR OPCIÓN DEL SIDEBAR
    # ========================================================

    def crear_opcion(texto, icono, seccion):

        etiqueta = ft.Text(
            texto,
            size=14,
            color=COLOR_TEXT,
            weight=ft.FontWeight.W_500,
        )

        etiquetas_sidebar[seccion] = etiqueta

        opcion = ft.Container(
            padding=12,
            border_radius=10,

            bgcolor=(
                COLOR_ACTIVE
                if seccion == "home"
                else COLOR_SIDEBAR
            ),

            data=seccion,
            on_click=cambiar_seccion,

            content=ft.Row(
                [
                    ft.Icon(
                        icono,
                        size=21,
                        color=COLOR_PRIMARY,
                    ),

                    etiqueta,
                ],
                spacing=14,
                alignment=ft.MainAxisAlignment.START,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
        )

        opciones_sidebar[seccion] = opcion

        return opcion

    # ========================================================
    # LOGOTIPO
    # ========================================================

    logo_completo = ft.Text(
        "LikeADream",
        size=24,
        weight=ft.FontWeight.BOLD,
        color=COLOR_PRIMARY,
    )

    logo_corto = ft.Text(
        "LD",
        size=24,
        weight=ft.FontWeight.BOLD,
        color=COLOR_PRIMARY,
        visible=False,
    )

    subtitulo_logo = ft.Text(
        "ADMINISTRACIÓN",
        size=10,
        color=COLOR_SECONDARY,
        weight=ft.FontWeight.BOLD,
    )

    # ========================================================
    # BOTÓN COLAPSAR
    # ========================================================

    icono_colapsar = ft.Icon(
        ft.Icons.MENU,
        color=COLOR_PRIMARY,
        size=22,
    )

    boton_colapsar = ft.Container(
        padding=10,
        border_radius=10,
        bgcolor=COLOR_ACTIVE,
        on_click=lambda e: alternar_sidebar(),
        content=icono_colapsar,
    )

    # ========================================================
    # ALTERNAR SIDEBAR
    # ========================================================

    def alternar_sidebar():

        nonlocal sidebar_collapsed

        sidebar_collapsed = not sidebar_collapsed

        sidebar.width = (
            78 if sidebar_collapsed else 250
        )

        logo_completo.visible = not sidebar_collapsed
        logo_corto.visible = sidebar_collapsed
        subtitulo_logo.visible = not sidebar_collapsed

        for etiqueta in etiquetas_sidebar.values():
            etiqueta.visible = not sidebar_collapsed

        for opcion in opciones_sidebar.values():

            opcion.content.alignment = (
                ft.MainAxisAlignment.CENTER
                if sidebar_collapsed
                else ft.MainAxisAlignment.START
            )

        page.update()

    # ========================================================
    # PERFIL
    # ========================================================

    perfil = ft.Container(
        padding=10,

        content=ft.Row(
            [
                ft.Container(
                    width=38,
                    height=38,
                    border_radius=25,
                    bgcolor=COLOR_ACTIVE,
                    alignment=ft.Alignment.CENTER,

                    content=ft.Icon(
                        ft.Icons.PERSON,
                        color=COLOR_PRIMARY,
                    ),
                ),

                ft.Column(
                    [
                        ft.Text(
                            "Administrador",
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color=COLOR_TEXT,
                        ),

                        ft.Text(
                            "LikeADream",
                            size=11,
                            color=COLOR_SECONDARY,
                        ),
                    ],
                    spacing=2,
                ),
            ],
            spacing=10,
        ),
    )

    # ========================================================
    # CONFIGURACIÓN
    # ========================================================

    opcion_configuracion = crear_opcion(
        "Configuración",
        ft.Icons.SETTINGS,
        "configuracion",
    )

    # ========================================================
    # SIDEBAR
    # ========================================================

    sidebar = ft.Container(
        width=250,
        bgcolor=COLOR_SIDEBAR,
        padding=15,
        animate=250,

        content=ft.Column(
            [
                # HEADER

                ft.Row(
                    [
                        logo_completo,
                        logo_corto,
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),

                subtitulo_logo,

                ft.Container(height=5),

                boton_colapsar,

                ft.Divider(
                    color=COLOR_BORDER,
                ),

                # MENÚ PRINCIPAL

                ft.Text(
                    "MENÚ PRINCIPAL",
                    size=10,
                    color=COLOR_SECONDARY,
                    weight=ft.FontWeight.BOLD,
                ),

                crear_opcion(
                    "Dashboard",
                    ft.Icons.DASHBOARD,
                    "home",
                ),

                crear_opcion(
                    "Ventas",
                    ft.Icons.BAR_CHART,
                    "ventas",
                ),

                crear_opcion(
                    "Pedidos",
                    ft.Icons.INVENTORY_2,
                    "pedidos",
                ),

                crear_opcion(
                    "Clientes",
                    ft.Icons.PEOPLE,
                    "clientes",
                ),

                crear_opcion(
                    "Productos",
                    ft.Icons.CAKE,
                    "productos",
                ),

                crear_opcion(
                    "Calendario",
                    ft.Icons.CALENDAR_MONTH,
                    "calendario",
                ),

                # ESPACIO FLEXIBLE

                ft.Container(
                    expand=True,
                ),

                ft.Divider(
                    color=COLOR_BORDER,
                ),

                # CONFIGURACIÓN

                opcion_configuracion,

                # PERFIL

                perfil,

                # FOOTER

                ft.Text(
                    "LikeADream © 2026",
                    size=10,
                    color=COLOR_SECONDARY,
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
            spacing=8,
            expand=True,
        ),
    )

    # ========================================================
    # CONTENEDORES PRINCIPALES
    # ========================================================

    separador_sidebar = ft.VerticalDivider(
        width=1,
        color=COLOR_BORDER,
    )

    contenedor_principal = ft.Container(
        expand=True,
        bgcolor=COLOR_BACKGROUND,
        content=contenido,
    )

    # ========================================================
    # CAMBIAR TEMA
    # ========================================================

    def apply_theme(theme):

        nonlocal current_theme
        nonlocal colors
        nonlocal COLOR_ACTIVE
        nonlocal COLOR_BACKGROUND
        nonlocal COLOR_SIDEBAR
        nonlocal COLOR_TEXT
        nonlocal COLOR_SECONDARY
        nonlocal COLOR_BORDER

        current_theme = theme
        colors = get_theme_colors(theme)

        COLOR_ACTIVE = colors["active"]
        COLOR_BACKGROUND = colors["background"]
        COLOR_SIDEBAR = colors["sidebar"]
        COLOR_TEXT = colors["text"]
        COLOR_SECONDARY = colors["secondary"]
        COLOR_BORDER = colors["border"]

        # Tema general de Flet

        page.theme_mode = (
            ft.ThemeMode.DARK
            if theme == "dark"
            else ft.ThemeMode.LIGHT
        )

        # Fondo principal

        contenedor_principal.bgcolor = COLOR_BACKGROUND

        # Sidebar

        sidebar.bgcolor = COLOR_SIDEBAR

        # Separador

        separador_sidebar.color = COLOR_BORDER

        # Opciones del menú

        for nombre, opcion in opciones_sidebar.items():

            opcion.bgcolor = (
                COLOR_ACTIVE
                if nombre == seccion_actual["value"]
                else COLOR_SIDEBAR
            )

            opcion.content.controls[1].color = COLOR_TEXT

        # Subtítulo

        subtitulo_logo.color = COLOR_SECONDARY

        # Perfil

        perfil.bgcolor = COLOR_SIDEBAR

        # Recargar vista actual

        contenido.content = secciones[
            seccion_actual["value"]
        ](page)

        page.update()

    # ========================================================
    # CARGAR DASHBOARD
    # ========================================================

    contenido.content = dashboard_view(page)

    # ========================================================
    # ESTRUCTURA PRINCIPAL
    # ========================================================

    return ft.Row(
        [
            sidebar,
            separador_sidebar,
            contenedor_principal,
        ],
        spacing=0,
        expand=True,
    )
