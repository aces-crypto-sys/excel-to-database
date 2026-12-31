
import flet as ft

import calendar as pycalendar

from datetime import date
from collections import defaultdict

from src.database import SessionLocal
from src.models import Order, Customer, Product, Status


def calendar_view(page: ft.Page):

    # =========================================
    # ESTADO DEL CALENDARIO
    # =========================================

    today = date.today()

    selected_date = today
    current_year = today.year
    current_month = today.month

    # =========================================
    # COMPONENTES
    # =========================================

    month_title = ft.Text(
        "",
        size=22,
        weight=ft.FontWeight.BOLD
    )

    calendar_grid = ft.Column(
        spacing=5
    )

    orders_list = ft.Column(
        spacing=10
    )

    selected_title = ft.Text(
        "",
        size=20,
        weight=ft.FontWeight.BOLD
    )

    message = ft.Text(
        "",
        size=13,
        color=ft.Colors.RED_400
    )

    total_orders = ft.Text(
        "0",
        size=24,
        weight=ft.FontWeight.BOLD
    )

    pending_orders = ft.Text(
        "0",
        size=24,
        weight=ft.FontWeight.BOLD
    )

    delivered_orders = ft.Text(
        "0",
        size=24,
        weight=ft.FontWeight.BOLD
    )

    cancelled_orders = ft.Text(
        "0",
        size=24,
        weight=ft.FontWeight.BOLD
    )

    # Fechas que tienen pedidos programados
    delivery_dates = defaultdict(int)

    # =========================================
    # COLORES DE ESTADOS
    # =========================================

    def status_color(status_name):

        status_name = status_name.upper()

        if status_name == "ENTREGADO":
            return ft.Colors.GREEN_100

        elif status_name == "PENDIENTE":
            return ft.Colors.ORANGE_100

        elif status_name == "CANCELADO":
            return ft.Colors.RED_100

        return ft.Colors.GREY_200

    # =========================================
    # CARGAR FECHAS CON ENTREGAS
    # =========================================

    def load_delivery_dates():

        delivery_dates.clear()

        with SessionLocal() as session:

            results = (
                session.query(Order.delivery_date)
                .join(
                    Status,
                    Order.status_id == Status.status_id
                )
                .filter(
                    Order.delivery_date.isnot(None)
                )
                .all()
            )

            for result in results:

                delivery_date = result[0]

                if delivery_date:
                    delivery_dates[delivery_date] += 1

    # =========================================
    # CARGAR PEDIDOS DE UN DÍA
    # =========================================

    def load_day_orders():

        orders_list.controls.clear()
        message.value = ""

        with SessionLocal() as session:

            results = (
                session.query(
                    Order,
                    Customer,
                    Product,
                    Status
                )
                .join(
                    Customer,
                    Order.customer_id == Customer.customer_id
                )
                .join(
                    Product,
                    Order.product_id == Product.product_id
                )
                .join(
                    Status,
                    Order.status_id == Status.status_id
                )
                .filter(
                    Order.delivery_date == selected_date
                )
                .order_by(Order.order_id)
                .all()
            )

            # -------------------------
            # INDICADORES
            # -------------------------

            total_orders.value = str(len(results))

            pending_orders.value = str(
                sum(
                    1 for order, customer, product, status in results
                    if status.status_name.upper() == "PENDIENTE"
                )
            )

            delivered_orders.value = str(
                sum(
                    1 for order, customer, product, status in results
                    if status.status_name.upper() == "ENTREGADO"
                )
            )

            cancelled_orders.value = str(
                sum(
                    1 for order, customer, product, status in results
                    if status.status_name.upper() == "CANCELADO"
                )
            )

            # -------------------------
            # SIN PEDIDOS
            # -------------------------

            if not results:

                orders_list.controls.append(
                    ft.Container(
                        padding=25,
                        bgcolor=ft.Colors.WHITE,
                        border_radius=12,

                        content=ft.Column(
                            controls=[
                                ft.Icon(
                                    ft.Icons.EVENT_AVAILABLE,
                                    size=40,
                                    color=ft.Colors.GREY_400
                                ),

                                ft.Text(
                                    "No hay entregas programadas.",
                                    size=15,
                                    color=ft.Colors.GREY_600
                                ),

                                ft.Text(
                                    "Los nuevos pedidos aparecerán aquí "
                                    "cuando tengan fecha de entrega.",
                                    size=12,
                                    color=ft.Colors.GREY_500,
                                    text_align=ft.TextAlign.CENTER
                                )
                            ],

                            horizontal_alignment=(
                                ft.CrossAxisAlignment.CENTER
                            ),

                            spacing=8
                        )
                    )
                )

            # -------------------------
            # TARJETAS DE PEDIDOS
            # -------------------------

            for order, customer, product, status in results:

                status_name = status.status_name.upper()

                order_date_text = (
                    order.order_date.strftime("%d/%m/%Y")
                    if order.order_date
                    else "-"
                )

                delivery_date_text = (
                    order.delivery_date.strftime("%d/%m/%Y")
                    if order.delivery_date
                    else "-"
                )

                orders_list.controls.append(

                    ft.Container(
                        padding=16,
                        bgcolor=ft.Colors.WHITE,
                        border_radius=12,

                        border=ft.Border.all(
                            1,
                            ft.Colors.GREY_200
                        ),

                        content=ft.Column(
                            controls=[

                                # ENCABEZADO

                                ft.Row(
                                    controls=[

                                        ft.Text(
                                            f"Pedido #{order.order_id}",
                                            size=16,
                                            weight=ft.FontWeight.BOLD
                                        ),

                                        ft.Container(
                                            padding=8,
                                            border_radius=8,
                                            bgcolor=status_color(
                                                status_name
                                            ),

                                            content=ft.Text(
                                                status_name,
                                                size=11,
                                                weight=ft.FontWeight.BOLD
                                            )
                                        )

                                    ],

                                    alignment=(
                                        ft.MainAxisAlignment.SPACE_BETWEEN
                                    )
                                ),

                                ft.Divider(),

                                # CLIENTE

                                ft.Row(
                                    controls=[
                                        ft.Icon(
                                            ft.Icons.PERSON,
                                            color=ft.Colors.BLUE_GREY_400
                                        ),

                                        ft.Column(
                                            controls=[
                                                ft.Text(
                                                    "Cliente",
                                                    size=11,
                                                    color=ft.Colors.GREY_500
                                                ),

                                                ft.Text(
                                                    customer.customer_name,
                                                    weight=ft.FontWeight.BOLD
                                                )
                                            ],
                                            spacing=2
                                        )
                                    ]
                                ),

                                # PRODUCTO

                                ft.Row(
                                    controls=[
                                        ft.Icon(
                                            ft.Icons.CAKE,
                                            color=ft.Colors.BLUE_GREY_400
                                        ),

                                        ft.Column(
                                            controls=[
                                                ft.Text(
                                                    "Producto",
                                                    size=11,
                                                    color=ft.Colors.GREY_500
                                                ),

                                                ft.Text(
                                                    product.flavor,
                                                    weight=ft.FontWeight.BOLD
                                                ),

                                                ft.Text(
                                                    f"Relleno: "
                                                    f"{product.fillings or 'Sin relleno'}",
                                                    size=12
                                                )
                                            ],
                                            spacing=2
                                        )
                                    ]
                                ),

                                # FECHAS

                                ft.Row(
                                    controls=[
                                        ft.Icon(
                                            ft.Icons.CALENDAR_MONTH,
                                            color=ft.Colors.BLUE_GREY_400
                                        ),

                                        ft.Column(
                                            controls=[
                                                ft.Text(
                                                    f"Fecha del pedido: "
                                                    f"{order_date_text}",
                                                    size=12
                                                ),

                                                ft.Text(
                                                    f"Fecha de entrega: "
                                                    f"{delivery_date_text}",
                                                    size=12,
                                                    weight=ft.FontWeight.BOLD
                                                )
                                            ],
                                            spacing=3
                                        )
                                    ]
                                ),

                                # DETALLES

                                ft.Divider(),

                                ft.Row(
                                    controls=[

                                        ft.Column(
                                            controls=[
                                                ft.Text(
                                                    "Personas",
                                                    size=11,
                                                    color=ft.Colors.GREY_500
                                                ),

                                                ft.Text(
                                                    str(order.persons),
                                                    weight=ft.FontWeight.BOLD
                                                )
                                            ],
                                            spacing=3
                                        ),

                                        ft.Column(
                                            controls=[
                                                ft.Text(
                                                    "Monto",
                                                    size=11,
                                                    color=ft.Colors.GREY_500
                                                ),

                                                ft.Text(
                                                    f"${order.amount:,.2f}",
                                                    weight=ft.FontWeight.BOLD,
                                                    color=ft.Colors.GREEN_700
                                                )
                                            ],
                                            spacing=3
                                        )

                                    ],

                                    alignment=(
                                        ft.MainAxisAlignment.SPACE_BETWEEN
                                    )
                                ),

                                ft.Text(
                                    f"Recomendado por: "
                                    f"{order.recommended_by or '-'}",
                                    size=12,
                                    color=ft.Colors.GREY_600
                                )

                            ],

                            spacing=10
                        )
                    )
                )

        selected_title.value = (
            f"Entregas del {selected_date.strftime('%d/%m/%Y')}"
        )

    # =========================================
    # SELECCIONAR DÍA
    # =========================================

    def select_day(day):

        nonlocal selected_date

        selected_date = date(
            current_year,
            current_month,
            day
        )

        render_calendar()
        load_day_orders()

        page.update()

    # =========================================
    # CONSTRUIR CALENDARIO
    # =========================================

    def render_calendar():

        calendar_grid.controls.clear()

        month_title.value = (
            f"{pycalendar.month_name[current_month]} "
            f"{current_year}"
        )

        # Encabezados de días

        headers = [
            "Lun",
            "Mar",
            "Mié",
            "Jue",
            "Vie",
            "Sáb",
            "Dom"
        ]

        calendar_grid.controls.append(

            ft.Row(
                controls=[
                    ft.Container(
                        expand=True,
                        alignment=ft.Alignment.CENTER,

                        content=ft.Text(
                            day,
                            weight=ft.FontWeight.BOLD,
                            size=12,
                            color=ft.Colors.GREY_700
                        )
                    )

                    for day in headers
                ],

                spacing=3
            )
        )

        # Semanas del mes

        weeks = pycalendar.monthcalendar(
            current_year,
            current_month
        )

        for week in weeks:

            day_controls = []

            for day in week:

                if day == 0:

                    day_controls.append(
                        ft.Container(
                            expand=True,
                            height=55
                        )
                    )

                    continue

                current_date = date(
                    current_year,
                    current_month,
                    day
                )

                selected = (
                    selected_date == current_date
                )

                is_today = (
                    today == current_date
                )

                has_orders = (
                    delivery_dates.get(current_date, 0) > 0
                )

                # COLOR DEL DÍA

                if selected:

                    bgcolor = ft.Colors.BLUE_600
                    text_color = ft.Colors.WHITE

                elif has_orders:

                    bgcolor = ft.Colors.GREEN_50
                    text_color = ft.Colors.GREEN_900

                elif is_today:

                    bgcolor = ft.Colors.BLUE_50
                    text_color = ft.Colors.BLUE_900

                else:

                    bgcolor = ft.Colors.WHITE
                    text_color = ft.Colors.BLACK

                # INDICADOR DE PEDIDOS

                day_content = ft.Column(
                    controls=[

                        ft.Text(
                            str(day),
                            weight=(
                                ft.FontWeight.BOLD
                                if selected or is_today or has_orders
                                else ft.FontWeight.NORMAL
                            ),
                            color=text_color
                        ),

                        ft.Text(
                            f"• {delivery_dates[current_date]}",
                            size=9,
                            color=text_color
                        ) if has_orders else ft.Container(
                            height=10
                        )

                    ],

                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=0
                )

                day_controls.append(

                    ft.Container(
                        expand=True,
                        height=55,
                        border_radius=9,
                        bgcolor=bgcolor,

                        border=(
                            ft.Border.all(
                                2,
                                ft.Colors.BLUE_600
                            )
                            if selected
                            else ft.Border.all(
                                1,
                                ft.Colors.GREY_200
                            )
                        ),

                        alignment=ft.Alignment.CENTER,

                        content=day_content,

                        on_click=lambda e, d=day: select_day(d)
                    )
                )

            calendar_grid.controls.append(

                ft.Row(
                    controls=day_controls,
                    spacing=3
                )
            )

    # =========================================
    # CAMBIAR MES
    # =========================================

    def change_month(direction):

        nonlocal current_month
        nonlocal current_year
        nonlocal selected_date

        current_month += direction

        if current_month > 12:

            current_month = 1
            current_year += 1

        elif current_month < 1:

            current_month = 12
            current_year -= 1

        last_day = pycalendar.monthrange(
            current_year,
            current_month
        )[1]

        selected_date = date(
            current_year,
            current_month,
            min(selected_date.day, last_day)
        )

        render_calendar()
        load_day_orders()

        page.update()

    # =========================================
    # IR A HOY
    # =========================================

    def go_today(e):

        nonlocal current_month
        nonlocal current_year
        nonlocal selected_date

        current_month = today.month
        current_year = today.year
        selected_date = today

        render_calendar()
        load_day_orders()

        page.update()

    # =========================================
    # RECARGAR DATOS
    # =========================================

    def refresh_calendar(e):

        load_delivery_dates()
        render_calendar()
        load_day_orders()

        page.update()

    # =========================================
    # INDICADORES
    # =========================================

    indicators = ft.ResponsiveRow(
        controls=[

            ft.Container(
                col={"xs": 6, "md": 3},
                padding=12,
                bgcolor=ft.Colors.BLUE_50,
                border_radius=10,

                content=ft.Column(
                    controls=[
                        ft.Text(
                            "Total pedidos",
                            size=12
                        ),
                        total_orders
                    ],
                    spacing=4
                )
            ),

            ft.Container(
                col={"xs": 6, "md": 3},
                padding=12,
                bgcolor=ft.Colors.ORANGE_50,
                border_radius=10,

                content=ft.Column(
                    controls=[
                        ft.Text(
                            "Pendientes",
                            size=12
                        ),
                        pending_orders
                    ],
                    spacing=4
                )
            ),

            ft.Container(
                col={"xs": 6, "md": 3},
                padding=12,
                bgcolor=ft.Colors.GREEN_50,
                border_radius=10,

                content=ft.Column(
                    controls=[
                        ft.Text(
                            "Entregados",
                            size=12
                        ),
                        delivered_orders
                    ],
                    spacing=4
                )
            ),

            ft.Container(
                col={"xs": 6, "md": 3},
                padding=12,
                bgcolor=ft.Colors.RED_50,
                border_radius=10,

                content=ft.Column(
                    controls=[
                        ft.Text(
                            "Cancelados",
                            size=12
                        ),
                        cancelled_orders
                    ],
                    spacing=4
                )
            )

        ],

        spacing=8,
        run_spacing=8
    )

    # =========================================
    # INICIALIZACIÓN
    # =========================================

    load_delivery_dates()
    render_calendar()
    load_day_orders()

    # =========================================
    # INTERFAZ
    # =========================================

    return ft.Column(

        controls=[

            # HEADER

            ft.Row(
                controls=[

                    ft.Column(
                        controls=[

                            ft.Text(
                                "Calendario de producción",
                                size=27,
                                weight=ft.FontWeight.BOLD
                            ),

                            ft.Text(
                                "Organiza y consulta las entregas "
                                "de LikeADream.",
                                color=ft.Colors.GREY_600,
                                size=13
                            )

                        ],

                        spacing=4
                    ),

                    ft.Row(
                        controls=[

                            ft.IconButton(
                                icon=ft.Icons.REFRESH,
                                tooltip="Actualizar calendario",
                                on_click=refresh_calendar
                            ),

                            ft.IconButton(
                                icon=ft.Icons.TODAY,
                                tooltip="Ir a hoy",
                                on_click=go_today
                            )

                        ]
                    )

                ],

                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            ),

            ft.Divider(),

            # INDICADORES

            indicators,

            # CALENDARIO

            ft.Container(
                padding=15,
                bgcolor=ft.Colors.WHITE,
                border_radius=12,

                content=ft.Column(
                    controls=[

                        ft.Row(
                            controls=[

                                ft.IconButton(
                                    icon=ft.Icons.CHEVRON_LEFT,
                                    on_click=lambda e: change_month(-1)
                                ),

                                month_title,

                                ft.IconButton(
                                    icon=ft.Icons.CHEVRON_RIGHT,
                                    on_click=lambda e: change_month(1)
                                )

                            ],

                            alignment=(
                                ft.MainAxisAlignment.SPACE_BETWEEN
                            )
                        ),

                        calendar_grid

                    ],

                    spacing=15
                )
            ),

            # LEYENDA

            ft.Row(
                controls=[

                    ft.Row(
                        controls=[
                            ft.Container(
                                width=10,
                                height=10,
                                bgcolor=ft.Colors.GREEN_200,
                                border_radius=5
                            ),
                            ft.Text(
                                "Con entregas",
                                size=11
                            )
                        ],
                        spacing=5
                    ),

                    ft.Row(
                        controls=[
                            ft.Container(
                                width=10,
                                height=10,
                                bgcolor=ft.Colors.BLUE_600,
                                border_radius=5
                            ),
                            ft.Text(
                                "Seleccionado",
                                size=11
                            )
                        ],
                        spacing=5
                    )

                ],

                wrap=True,
                spacing=15
            ),

            ft.Divider(),

            # PEDIDOS DEL DÍA

            selected_title,

            message,

            orders_list

        ],

        spacing=15,
        expand=True,
        scroll=ft.ScrollMode.AUTO
    )
