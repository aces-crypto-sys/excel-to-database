import flet as ft

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker

from auth import check_login
from home import home_view


# =========================
# DATABASE
# =========================

DATABASE_URL = URL.create(
    drivername="postgresql",
    username="postgres",
    password="TdJ697/.W1u",
    host="127.0.0.1",
    port=5432,
    database="likeadream_db"
)

engine = create_engine(DATABASE_URL)

Session = sessionmaker(bind=engine)


# =========================
# LOGIN
# =========================

def main(page: ft.Page):

    page.title = "LikeADream - Login"

    page.window.width = 450
    page.window.height = 650

    page.padding = 0
    page.bgcolor = "#F799D8"

    # =========================
    # USERNAME
    # =========================

    username = ft.TextField(
        label="Usuario",
        hint_text="Ingresa tu usuario",
        prefix_icon=ft.Icons.PERSON,
        border_radius=10,
        width=320,
    )

    # =========================
    # PASSWORD
    # =========================

    password = ft.TextField(
        label="Contraseña",
        hint_text="Ingresa tu contraseña",
        prefix_icon=ft.Icons.LOCK,
        password=True,
        can_reveal_password=True,
        border_radius=10,
        width=320,
    )

    # =========================
    # MESSAGE
    # =========================

    message = ft.Text(
        "",
        size=14,
        text_align=ft.TextAlign.CENTER,
    )

    # =========================
    # LOGIN
    # =========================

    def login(e):

        # -------------------------
        # VALIDAR CAMPOS
        # -------------------------

        if not username.value or not password.value:

            message.value = (
                "Ingresa usuario y contraseña"
            )

            message.color = ft.Colors.RED

            page.update()

            return

        session = Session()

        try:

            # -------------------------
            # CHECK LOGIN
            # -------------------------

            result = check_login(
                session,
                username.value,
                password.value
            )

            # -------------------------
            # LOGIN CORRECTO
            # -------------------------

            if result:

                print(
                    f"Acceso exitoso para: {username.value}"
                )

                # Eliminar Login
                page.controls.clear()

                # Cambiar apariencia
                page.bgcolor = "#F5F6FA"

                page.window.width = 1200
                page.window.height = 800

                # Mostrar Home
                page.add(
                    home_view(page)
                )

                page.update()

                return

            # -------------------------
            # LOGIN INCORRECTO
            # -------------------------

            message.value = (
                "Usuario o contraseña incorrectos"
            )

            message.color = ft.Colors.RED

        except Exception as error:

            print("ERROR AL INICIAR SESIÓN:")
            print(type(error).__name__)
            print(repr(error))

            message.value = (
                "Error de conexión con la base de datos"
            )

            message.color = ft.Colors.RED

        finally:

            session.close()

        page.update()

    # =========================
    # LOGIN BUTTON
    # =========================

    login_button = ft.Button(
        "Iniciar sesión",
        width=320,
        height=50,
        on_click=login,
    )

    # =========================
    # INTERFACE
    # =========================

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

                    ft.Container(
                        height=15
                    ),

                    username,

                    password,

                    ft.Container(
                        height=5
                    ),

                    login_button,

                    message,
                ],

                horizontal_alignment=(
                    ft.CrossAxisAlignment.CENTER
                ),

                alignment=(
                    ft.MainAxisAlignment.CENTER
                ),

                spacing=12,
            ),
        )
    )


# =========================
# RUN
# =========================

ft.run(main)