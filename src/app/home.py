import flet as ft


# ============================================================
# HOME
# ============================================================

def home_view(page: ft.Page):

    # ========================================================
    # CONTENIDO PRINCIPAL
    # ========================================================

    contenido = ft.Container(
        expand=True
    )

    # ========================================================
    # CAMBIAR SECCIÓN
    # ========================================================

    def cambiar_seccion(e):

        seccion = e.control.data

        if seccion == "home":

            contenido.content = dashboard()

        elif seccion == "pedidos":

            contenido.content = pedidos_view()

        elif seccion == "ventas":

            contenido.content = ventas_view()

        elif seccion == "cumpleanos":

            contenido.content = cumpleanos_view()

        page.update()

    # ========================================================
    # TARJETAS DE ESTADÍSTICAS
    # ========================================================

    def stat_card(
        titulo,
        valor,
        icono
    ):

        return ft.Container(

            expand=True,

            padding=20,

            border_radius=15,

            bgcolor=ft.Colors.WHITE,

            content=ft.Row(
                [

                    ft.Icon(
                        icono,
                        size=35,
                    ),

                    ft.Column(
                        [

                            ft.Text(
                                titulo,
                                size=14,
                                color=ft.Colors.GREY_600,
                            ),

                            ft.Text(
                                valor,
                                size=25,
                                weight=ft.FontWeight.BOLD,
                            ),
                        ],

                        spacing=5,
                    ),
                ]
            )
        )

    # ========================================================
    # GRÁFICA DE VENTAS
    # ========================================================

    def ventas_chart():

        datos = [
            10000,
            13000,
            9000,
            17000,
            15000,
            19000,
            22000,
            18000,
            21000,
            24000,
            27000,
            30000,
        ]

        meses = [
            "Ene",
            "Feb",
            "Mar",
            "Abr",
            "May",
            "Jun",
            "Jul",
            "Ago",
            "Sep",
            "Oct",
            "Nov",
            "Dic",
        ]

        maximo = max(datos)

        barras = []

        for mes, valor in zip(
            meses,
            datos
        ):

            altura = int(
                (valor / maximo) * 240
            )

            barra = ft.Column(

                [

                    ft.Text(
                        f"${valor:,.0f}",
                        size=10,
                    ),

                    ft.Container(
                        width=30,
                        height=altura,
                        bgcolor="#F799D8",
                        border_radius=5,
                    ),

                    ft.Text(
                        mes,
                        size=11,
                    ),
                ],

                horizontal_alignment=(
                    ft.CrossAxisAlignment.CENTER
                ),

                alignment=(
                    ft.MainAxisAlignment.END
                ),

            )

            barras.append(barra)

        # -------------------------
        # SELECTOR DE AÑO
        # -------------------------

        selector = ft.Dropdown(

            label="Año",

            width=160,

            value="2026",

            options=[
                ft.DropdownOption("Todos"),
                ft.DropdownOption("2026"),
                ft.DropdownOption("2025"),
                ft.DropdownOption("2024"),
            ],
        )

        # -------------------------
        # CONTENEDOR
        # -------------------------

        return ft.Container(

            padding=20,

            border_radius=15,

            bgcolor=ft.Colors.WHITE,

            content=ft.Column(
                [

                    ft.Row(
                        [

                            ft.Text(
                                "Reporte de ventas",
                                size=20,
                                weight=ft.FontWeight.BOLD,
                            ),

                            selector,

                        ],

                        alignment=(
                            ft.MainAxisAlignment
                            .SPACE_BETWEEN
                        ),
                    ),

                    ft.Container(
                        height=20
                    ),

                    ft.Container(

                        height=320,

                        content=ft.Row(

                            barras,

                            alignment=(
                                ft.MainAxisAlignment
                                .SPACE_EVENLY
                            ),

                            vertical_alignment=(
                                ft.CrossAxisAlignment.END
                            ),
                        ),
                    ),
                ]
            )
        )

    # ========================================================
    # CALENDARIO
    # ========================================================

    def calendario():

        fecha = ft.Text(
            "Selecciona una fecha",
            color=ft.Colors.GREY_600,
        )

        def seleccionar_fecha(e):

            if e.control.value:

                fecha.value = (
                    f"Fecha seleccionada: "
                    f"{e.control.value}"
                )

                page.update()

        date_field = ft.TextField(
            label="Fecha",
            read_only=True,
            width=250,
        )

        def abrir_calendario(e):

            # Dependiendo de tu versión de Flet,
            # esta parte puede cambiar.
            # Primero dejamos el campo preparado.

            fecha.value = "Calendario disponible"

            page.update()

        return ft.Container(

            expand=True,

            padding=20,

            border_radius=15,

            bgcolor=ft.Colors.WHITE,

            content=ft.Column(
                [

                    ft.Text(
                        "Cumpleaños",
                        size=20,
                        weight=ft.FontWeight.BOLD,
                    ),

                    ft.Text(
                        "Consulta los cumpleaños registrados.",
                        color=ft.Colors.GREY_600,
                    ),

                    ft.Container(
                        height=15
                    ),

                    date_field,

                    ft.Button(
                        "Abrir calendario",
                        icon=ft.Icons.CALENDAR_MONTH,
                        on_click=abrir_calendario,
                    ),

                    fecha,
                ]
            )
        )

    # ========================================================
    # AGREGAR PEDIDO
    # ========================================================

    def agregar_pedido():

        # -------------------------
        # CAMPOS
        # -------------------------

        cliente = ft.TextField(
            label="Cliente",
            prefix_icon=ft.Icons.PERSON,
        )

        producto = ft.TextField(
            label="Producto",
            prefix_icon=ft.Icons.INVENTORY_2,
        )

        cantidad = ft.TextField(
            label="Cantidad",
            prefix_icon=ft.Icons.NUMBERS,
        )

        precio = ft.TextField(
            label="Precio unitario",
            prefix_icon=ft.Icons.ATTACH_MONEY,
        )

        estado = ft.Dropdown(

            label="Estado",

            options=[
                ft.DropdownOption(
                    "PENDIENTE"
                ),

                ft.DropdownOption(
                    "ENTREGADO"
                ),

                ft.DropdownOption(
                    "CANCELADO"
                ),
            ],
        )

        metodo_pago = ft.Dropdown(

            label="Método de pago",

            options=[
                ft.DropdownOption(
                    "EFECTIVO"
                ),

                ft.DropdownOption(
                    "TARJETA"
                ),

                ft.DropdownOption(
                    "TRANSFERENCIA"
                ),
            ],
        )

        notas = ft.TextField(
            label="Notas",
            multiline=True,
            min_lines=2,
        )

        mensaje = ft.Text(
            "",
            size=13,
        )

        # -------------------------
        # GUARDAR
        # -------------------------

        def guardar_pedido(e):

            if not cliente.value:

                mensaje.value = (
                    "Ingresa el cliente."
                )

                mensaje.color = ft.Colors.RED

                page.update()

                return

            if not producto.value:

                mensaje.value = (
                    "Ingresa el producto."
                )

                mensaje.color = ft.Colors.RED

                page.update()

                return

            print(
                "CLIENTE:",
                cliente.value
            )

            print(
                "PRODUCTO:",
                producto.value
            )

            print(
                "CANTIDAD:",
                cantidad.value
            )

            print(
                "PRECIO:",
                precio.value
            )

            print(
                "ESTADO:",
                estado.value
            )

            print(
                "MÉTODO:",
                metodo_pago.value
            )

            print(
                "NOTAS:",
                notas.value
            )

            mensaje.value = (
                "Pedido preparado correctamente."
            )

            mensaje.color = ft.Colors.GREEN

            page.update()

        # -------------------------
        # INTERFACE
        # -------------------------

        return ft.Container(

            expand=True,

            padding=20,

            border_radius=15,

            bgcolor=ft.Colors.WHITE,

            content=ft.Column(
                [

                    ft.Text(
                        "Agregar pedido",
                        size=20,
                        weight=ft.FontWeight.BOLD,
                    ),

                    cliente,

                    producto,

                    ft.Row(
                        [
                            cantidad,
                            precio,
                        ]
                    ),

                    estado,

                    metodo_pago,

                    notas,

                    ft.Button(
                        "Guardar pedido",
                        icon=ft.Icons.SAVE,
                        on_click=guardar_pedido,
                    ),

                    mensaje,
                ],

                scroll=ft.ScrollMode.AUTO,
            )
        )

    # ========================================================
    # DASHBOARD
    # ========================================================

    def dashboard():

        return ft.Column(

            [

                ft.Text(
                    "Dashboard",
                    size=30,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Text(
                    "Resumen general de tu negocio",
                    color=ft.Colors.GREY_600,
                ),

                ft.Container(
                    height=15
                ),

                # -------------------------
                # ESTADÍSTICAS
                # -------------------------

                ft.Row(
                    [

                        stat_card(
                            "Ventas",
                            "$125,430",
                            ft.Icons.ATTACH_MONEY,
                        ),

                        stat_card(
                            "Pedidos",
                            "342",
                            ft.Icons.INVENTORY_2,
                        ),

                        stat_card(
                            "Clientes",
                            "128",
                            ft.Icons.PEOPLE,
                        ),
                    ]
                ),

                ft.Container(
                    height=20
                ),

                # -------------------------
                # VENTAS
                # -------------------------

                ventas_chart(),

                ft.Container(
                    height=20
                ),

                # -------------------------
                # CALENDARIO + PEDIDO
                # -------------------------

                ft.Row(
                    [

                        calendario(),

                        agregar_pedido(),

                    ],

                    expand=True,
                ),
            ],

            scroll=ft.ScrollMode.AUTO,

            expand=True,
        )

    # ========================================================
    # PEDIDOS
    # ========================================================

    def pedidos_view():

        return ft.Column(

            [

                ft.Text(
                    "Pedidos",
                    size=30,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Text(
                    "Administración de pedidos",
                    color=ft.Colors.GREY_600,
                ),

                ft.Container(
                    height=20
                ),

                agregar_pedido(),

            ],

            scroll=ft.ScrollMode.AUTO,

        )

    # ========================================================
    # VENTAS
    # ========================================================

    def ventas_view():

        return ft.Column(

            [

                ft.Text(
                    "Reporte de ventas",
                    size=30,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Container(
                    height=20
                ),

                ventas_chart(),

            ],

            scroll=ft.ScrollMode.AUTO,

        )

    # ========================================================
    # CUMPLEAÑOS
    # ========================================================

    def cumpleanos_view():

        return ft.Column(

            [

                ft.Text(
                    "Cumpleaños",
                    size=30,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Text(
                    "Calendario de cumpleaños",
                    color=ft.Colors.GREY_600,
                ),

                ft.Container(
                    height=20
                ),

                calendario(),

            ],

            scroll=ft.ScrollMode.AUTO,

        )

    # ========================================================
    # SIDEBAR
    # ========================================================

    sidebar = ft.Container(

        width=230,

        padding=20,

        bgcolor=ft.Colors.WHITE,

        content=ft.Column(
            [

                ft.Text(
                    "LikeADream",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Text(
                    "Administrador",
                    size=13,
                    color=ft.Colors.GREY_600,
                ),

                ft.Divider(),

                ft.TextButton(
                    "Home",
                    icon=ft.Icons.HOME,
                    data="home",
                    on_click=cambiar_seccion,
                ),

                ft.TextButton(
                    "Pedidos",
                    icon=ft.Icons.INVENTORY_2,
                    data="pedidos",
                    on_click=cambiar_seccion,
                ),

                ft.TextButton(
                    "Ventas",
                    icon=ft.Icons.BAR_CHART,
                    data="ventas",
                    on_click=cambiar_seccion,
                ),

                ft.TextButton(
                    "Cumpleaños",
                    icon=ft.Icons.CAKE,
                    data="cumpleanos",
                    on_click=cambiar_seccion,
                ),

                ft.Divider(),

                ft.TextButton(
                    "Configuración",
                    icon=ft.Icons.SETTINGS,
                ),
            ],

            spacing=5,
        ),
    )

    # ========================================================
    # CARGAR DASHBOARD
    # ========================================================

    contenido.content = dashboard()

    # ========================================================
    # RETURN
    # ========================================================

    return ft.Row(

        [

            sidebar,

            ft.Container(
                expand=True,
                padding=30,
                content=contenido,
            ),
        ],

        expand=True,
    )