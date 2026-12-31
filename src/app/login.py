
import flet as ft
import traceback

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker

from src.config import (
    DB_USER,
    DB_PASSWORD,
    DB_HOST,
    DB_PORT,
    DB_NAME,
)

from .auth import check_login
from .home import home_view


# ============================================================
# DATABASE
# ============================================================

DATABASE_URL = URL.create(
    drivername="postgresql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME,
)

engine = create_engine(DATABASE_URL)

Session = sessionmaker(bind=engine)


# ============================================================
# LOGIN
# ============================================================

def main(page: ft.Page):

    page.title = "LikeADream - Login"

    page.window.width = 450
    page.window.height = 650

    page.padding = 0
    page.bgcolor = "#F799D8"

    # ========================================================
    # USERNAME
    # ========================================================

    username = ft.TextField(
        label="Usuario",
        hint_text="Ingresa tu usuario",
        prefix_icon=ft.Icons.PERSON,
        border_radius=10,
        width=320,
    )

    # ========================================================
    # PASSWORD
    # ========================================================

    password = ft.TextField(
        label="Contraseña",
        hint_text="Ingresa tu contraseña",
        prefix_icon=ft.Icons.LOCK,
        password=True,
        can_reveal_password=True,
        border_radius=10,
        width=320,
    )

    # ========================================================
    # MESSAGE
    # ========================================================

    message = ft.Text(
        "",
        size=14,
        text_align=ft.TextAlign.CENTER,
    )

    # ========================================================
    # LOGIN FUNCTION
    # ========================================================

    def login(e):

        if not username.value or not password.value:

            message.value = "Ingresa usuario y contraseña"
            message.color = ft.Colors.RED

            page.update()
            return

        session = Session()

        try:

            result = check_login(
                session,
                username.value,
                password.value,
            )

            if result:

                print(
                    f"Acceso exitoso para: {username.value}"
                )

                # IMPORTANTE:
                # Construimos el Home antes de eliminar el Login.

                try:

                    vista_home = home_view(page)

                except Exception as error:

                    print("\nERROR AL CONSTRUIR HOME:")
                    traceback.print_exc()

                    message.value = (
                        f"Error al cargar Home: {type(error).__name__}"
                    )

                    message.color = ft.Colors.RED

                    page.update()
                    return

                # Si Home se construyó correctamente,
                # ahora sí reemplazamos el Login.

                page.clean()

                page.title = "LikeADream - Administración"

                page.bgcolor = "#F5F6FA"

                page.window.width = 1200
                page.window.height = 800

                page.add(vista_home)

                page.update()

                print("Home cargado correctamente.")

                return

            else:

                message.value = (
                    "Usuario o contraseña incorrectos"
                )

                message.color = ft.Colors.RED

        except Exception:

            print("\nERROR AL INICIAR SESIÓN:")
            traceback.print_exc()

            message.value = (
                "Error al iniciar sesión. Revisa la terminal."
            )

            message.color = ft.Colors.RED

        finally:

            session.close()

        page.update()

    # ========================================================
    # LOGIN BUTTON
    # ========================================================

    login_button = ft.Button(
        "Iniciar sesión",
        width=320,
        height=50,
        on_click=login,
    )

    # ========================================================
    # INTERFACE
    # ========================================================

    page.add(

        ft.Container(
            expand=True,

            alignment=ft.Alignment.CENTER,

            content=ft.Column(
                [

                    ft.Icon(
                        ft.Icons.LOCK_PERSON,
                        size=70,
                    ),

                    ft.Text(
                        "Bienvenido",
                        size=30,
                        weight=ft.FontWeight.BOLD,
                    ),

                    ft.Text(
                        "Inicia sesión para continuar",
                        size=15,
                        color=ft.Colors.GREY_600,
                    ),

                    ft.Container(height=15),

                    username,

                    password,

                    ft.Container(height=5),

                    login_button,

                    message,

                ],

                horizontal_alignment=ft.CrossAxisAlignment.CENTER,

                alignment=ft.MainAxisAlignment.CENTER,

                spacing=12,
            ),
        )
    )


# ============================================================
# RUN
# ============================================================

ft.run(main)
