
import json
from pathlib import Path

import flet as ft

from sqlalchemy import text

from src.database import engine, DB_NAME, DB_HOST


# =========================================
# PREFERENCIAS LOCALES
# =========================================

PROJECT_ROOT = Path(__file__).resolve().parents[3]
SETTINGS_FILE = PROJECT_ROOT / "settings.json"


def load_preferences():

    try:
        if SETTINGS_FILE.exists():
            with open(SETTINGS_FILE, "r", encoding="utf-8") as file:
                return json.load(file)

    except Exception as error:
        print("ERROR AL LEER CONFIGURACIÓN:")
        print(repr(error))

    return {"theme": "light"}


def save_preferences(preferences):

    try:
        with open(SETTINGS_FILE, "w", encoding="utf-8") as file:
            json.dump(
                preferences,
                file,
                indent=4,
                ensure_ascii=False
            )

        return True

    except Exception as error:
        print("ERROR AL GUARDAR CONFIGURACIÓN:")
        print(repr(error))
        return False


# =========================================
# VISTA DE CONFIGURACIÓN
# =========================================

def settings_view(page: ft.Page, on_theme_change):

    preferences = load_preferences()

    current_theme = preferences.get("theme", "light")

    theme_dropdown = ft.Dropdown(
        label="Tema de la aplicación",
        value=current_theme,
        width=300,
        options=[
            ft.DropdownOption(
                key="light",
                text="Modo claro"
            ),
            ft.DropdownOption(
                key="dark",
                text="Modo oscuro"
            )
        ]
    )

    theme_message = ft.Text(
        "Tu preferencia se guarda automáticamente.",
        color=ft.Colors.GREY_600,
        size=13
    )

    database_message = ft.Text(
        "Pulsa el botón para comprobar la conexión.",
        color=ft.Colors.GREY_600,
        size=13
    )

    database_icon = ft.Icon(
        ft.Icons.STORAGE,
        color=ft.Colors.GREY_600,
        size=30
    )

    # =====================================
    # CAMBIAR TEMA
    # =====================================

    def change_theme(e):

        selected_theme = theme_dropdown.value

        if selected_theme not in ("light", "dark"):
            return

        preferences["theme"] = selected_theme

        if save_preferences(preferences):

            on_theme_change(selected_theme)

            theme_message.value = (
                "Tema oscuro activado."
                if selected_theme == "dark"
                else "Tema claro activado."
            )

            theme_message.color = ft.Colors.GREEN

        else:

            theme_message.value = (
                "No se pudo guardar la preferencia."
            )

            theme_message.color = ft.Colors.RED

        page.update()

    # =====================================
    # COMPROBAR BASE DE DATOS
    # =====================================

    def check_database(e=None):

        database_message.value = "Comprobando conexión..."
        database_message.color = ft.Colors.BLUE
        database_icon.name = ft.Icons.HOURGLASS_EMPTY

        page.update()

        try:

            with engine.connect() as connection:

                connection.execute(text("SELECT 1"))

            database_message.value = (
                f"Conexión correcta con PostgreSQL ({DB_NAME})."
            )

            database_message.color = ft.Colors.GREEN
            database_icon.name = ft.Icons.CHECK_CIRCLE

        except Exception as error:

            print("ERROR DE CONEXIÓN:")
            print(repr(error))

            database_message.value = (
                "No se pudo conectar con PostgreSQL."
            )

            database_message.color = ft.Colors.RED
            database_icon.name = ft.Icons.ERROR

        page.update()

    # =====================================
    # TARJETA DE CONFIGURACIÓN
    # =====================================

    appearance_card = ft.Container(
        padding=20,
        border_radius=12,
        bgcolor=ft.Colors.WHITE,
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Icon(
                            ft.Icons.PALETTE,
                            color="#A64D79",
                            size=25
                        ),
                        ft.Text(
                            "Apariencia",
                            size=18,
                            weight=ft.FontWeight.BOLD
                        )
                    ],
                    spacing=12
                ),

                ft.Text(
                    "Personaliza la apariencia de LikeADream.",
                    color=ft.Colors.GREY_600
                ),

                theme_dropdown,

                ft.Button(
                    "Aplicar tema",
                    icon=ft.Icons.DARK_MODE,
                    on_click=change_theme
                ),

                theme_message
            ],
            spacing=12
        )
    )

    database_card = ft.Container(
        padding=20,
        border_radius=12,
        bgcolor=ft.Colors.WHITE,
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        database_icon,
                        ft.Column(
                            controls=[
                                ft.Text(
                                    "Base de datos",
                                    size=18,
                                    weight=ft.FontWeight.BOLD
                                ),
                                ft.Text(
                                    "Estado de conexión PostgreSQL",
                                    color=ft.Colors.GREY_600,
                                    size=13
                                )
                            ],
                            spacing=3
                        )
                    ],
                    spacing=12
                ),

                ft.Text(
                    f"Servidor: {DB_HOST}",
                    size=14
                ),

                ft.Text(
                    f"Base de datos: {DB_NAME}",
                    size=14
                ),

                ft.Button(
                    "Comprobar conexión",
                    icon=ft.Icons.REFRESH,
                    on_click=check_database
                ),

                database_message
            ],
            spacing=12
        )
    )

    information_card = ft.Container(
        padding=20,
        border_radius=12,
        bgcolor=ft.Colors.WHITE,
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Icon(
                            ft.Icons.INFO_OUTLINE,
                            color="#A64D79",
                            size=25
                        ),
                        ft.Text(
                            "Información de LikeADream",
                            size=18,
                            weight=ft.FontWeight.BOLD
                        )
                    ],
                    spacing=12
                ),

                ft.Text("Aplicación: LikeADream"),
                ft.Text("Versión: 1.0.0"),
                ft.Text("Sistema de datos: PostgreSQL"),
                ft.Text("Interfaz: Python + Flet"),
                ft.Text(
                    "Sistema de gestión de pedidos, clientes y productos.",
                    color=ft.Colors.GREY_600,
                    size=13
                )
            ],
            spacing=10
        )
    )

    return ft.Column(
        controls=[
            ft.Text(
                "Configuración",
                size=28,
                weight=ft.FontWeight.BOLD
            ),

            ft.Text(
                "Administra las preferencias de LikeADream.",
                color=ft.Colors.GREY_600
            ),

            ft.Divider(),

            appearance_card,
            database_card,
            information_card
        ],
        spacing=18,
        expand=True,
        scroll=ft.ScrollMode.AUTO
    )
