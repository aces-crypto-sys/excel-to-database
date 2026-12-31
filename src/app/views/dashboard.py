
import flet as ft

from datetime import date
from decimal import Decimal

from sqlalchemy import func

from src.database import SessionLocal
from src.models import Customer, Order, Product, Status


def dashboard(page: ft.Page):

    # =========================================
    # COMPONENTES
    # =========================================

    total_orders_text = ft.Text(
        "0",
        size=28,
        weight=ft.FontWeight.BOLD
    )

    revenue_text = ft.Text(
        "$0.00",
        size=28,
        weight=ft.FontWeight.BOLD
    )

    pending_text = ft.Text(
        "0",
        size=28,
        weight=ft.FontWeight.BOLD
    )

    customers_text = ft.Text(
        "0",
        size=28,
        weight=ft.FontWeight.BOLD
    )

    delivered_text = ft.Text(
        "0",
        size=18,
        weight=ft.FontWeight.BOLD
    )

    cancelled_text = ft.Text(
        "0",
        size=18,
        weight=ft.FontWeight.BOLD
    )

    monthly_revenue_text = ft.Text(
        "$0.00",
        size=22,
        weight=ft.FontWeight.BOLD
    )

    message = ft.Text(
        "",
        size=13
    )

    recent_table = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("Pedido")),
            ft.DataColumn(ft.Text("Fecha")),
            ft.DataColumn(ft.Text("Cliente")),
            ft.DataColumn(ft.Text("Producto")),
            ft.DataColumn(ft.Text("Monto")),
            ft.DataColumn(ft.Text("Estado")),
        ],
        rows=[]
    )

    # =========================================
    # TARJETAS
    # =========================================

    def create_card(
        title,
        icon,
        value_control,
        color
    ):

        return ft.Container(

            expand=True,
            padding=20,
            border_radius=12,
            bgcolor=ft.Colors.WHITE,

            content=ft.Column(

                controls=[

                    ft.Row(
                        controls=[
                            ft.Icon(
                                icon,
                                color=color,
                                size=26
                            ),

                            ft.Text(
                                title,
                                size=14,
                                color=ft.Colors.GREY_700
                            )
                        ]
                    ),

                    value_control

                ],

                spacing=12
            )
        )

    # =========================================
    # CARGAR INFORMACIÓN
    # =========================================

    def load_dashboard(e=None):

        try:

            with SessionLocal() as session:

                # ---------------------------------
                # CLIENTES
                # ---------------------------------

                total_customers = (
                    session.query(
                        func.count(Customer.customer_id)
                    ).scalar() or 0
                )

                # ---------------------------------
                # PEDIDOS
                # ---------------------------------

                total_orders = (
                    session.query(
                        func.count(Order.order_id)
                    ).scalar() or 0
                )

                # ---------------------------------
                # ESTADOS
                # ---------------------------------

                statuses = {
                    status.status_id: status.status_name.upper()
                    for status in session.query(Status).all()
                }

                pending_ids = [
                    sid for sid, name in statuses.items()
                    if name == "PENDIENTE"
                ]

                delivered_ids = [
                    sid for sid, name in statuses.items()
                    if name == "ENTREGADO"
                ]

                cancelled_ids = [
                    sid for sid, name in statuses.items()
                    if name == "CANCELADO"
                ]

                pending_orders = (
                    session.query(
                        func.count(Order.order_id)
                    )
                    .filter(
                        Order.status_id.in_(pending_ids)
                    )
                    .scalar() or 0
                ) if pending_ids else 0

                delivered_orders = (
                    session.query(
                        func.count(Order.order_id)
                    )
                    .filter(
                        Order.status_id.in_(delivered_ids)
                    )
                    .scalar() or 0
                ) if delivered_ids else 0

                cancelled_orders = (
                    session.query(
                        func.count(Order.order_id)
                    )
                    .filter(
                        Order.status_id.in_(cancelled_ids)
                    )
                    .scalar() or 0
                ) if cancelled_ids else 0

                # ---------------------------------
                # INGRESOS
                # No contar pedidos cancelados
                # ---------------------------------

                revenue_query = session.query(
                    func.coalesce(
                        func.sum(Order.amount),
                        0
                    )
                )

                if cancelled_ids:

                    revenue_query = revenue_query.filter(
                        ~Order.status_id.in_(cancelled_ids)
                    )

                total_revenue = (
                    revenue_query.scalar() or Decimal("0")
                )

                # ---------------------------------
                # INGRESOS DEL MES
                # ---------------------------------

                today = date.today()

                first_day = today.replace(day=1)

                if today.month == 12:
                    next_month = date(
                        today.year + 1, 1, 1
                    )
                else:
                    next_month = date(
                        today.year,
                        today.month + 1,
                        1
                    )

                monthly_query = session.query(
                    func.coalesce(
                        func.sum(Order.amount),
                        0
                    )
                ).filter(
                    Order.order_date >= first_day,
                    Order.order_date < next_month
                )

                if cancelled_ids:

                    monthly_query = monthly_query.filter(
                        ~Order.status_id.in_(cancelled_ids)
                    )

                monthly_revenue = (
                    monthly_query.scalar() or Decimal("0")
                )

                # ---------------------------------
                # ÚLTIMOS PEDIDOS
                # ---------------------------------

                recent_orders = (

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

                    .order_by(
                        Order.order_id.desc()
                    )

                    .limit(5)

                    .all()
                )

                # ---------------------------------
                # ACTUALIZAR TARJETAS
                # ---------------------------------

                total_orders_text.value = str(total_orders)

                revenue_text.value = (
                    f"${total_revenue:,.2f}"
                )

                pending_text.value = str(pending_orders)

                customers_text.value = str(total_customers)

                delivered_text.value = str(delivered_orders)

                cancelled_text.value = str(cancelled_orders)

                monthly_revenue_text.value = (
                    f"${monthly_revenue:,.2f}"
                )

                # ---------------------------------
                # ACTUALIZAR TABLA
                # ---------------------------------

                recent_table.rows = [

                    ft.DataRow(
                        cells=[

                            ft.DataCell(
                                ft.Text(f"#{order.order_id}")
                            ),

                            ft.DataCell(
                                ft.Text(
                                    str(order.order_date)
                                    if order.order_date else "-"
                                )
                            ),

                            ft.DataCell(
                                ft.Text(customer.customer_name)
                            ),

                            ft.DataCell(
                                ft.Text(product.flavor)
                            ),

                            ft.DataCell(
                                ft.Text(
                                    f"${order.amount:,.2f}"
                                )
                            ),

                            ft.DataCell(
                                ft.Text(status.status_name)
                            )

                        ]
                    )

                    for order, customer, product, status
                    in recent_orders
                ]

                message.value = (
                    "Información actualizada correctamente."
                )

                message.color = ft.Colors.GREEN

        except Exception as error:

            print("ERROR AL CARGAR DASHBOARD:")
            print(type(error).__name__)
            print(repr(error))

            message.value = (
                "No fue posible cargar la información."
            )

            message.color = ft.Colors.RED

        page.update()

    # =========================================
    # INICIALIZACIÓN
    # =========================================

    load_dashboard()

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
                                "Dashboard",
                                size=28,
                                weight=ft.FontWeight.BOLD
                            ),

                            ft.Text(
                                "Resumen general de LikeADream",
                                color=ft.Colors.GREY_600
                            )

                        ],
                        spacing=4
                    ),

                    ft.IconButton(
                        icon=ft.Icons.REFRESH,
                        tooltip="Actualizar información",
                        on_click=load_dashboard
                    )

                ],

                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            ),

            ft.Divider(),

            # INDICADORES PRINCIPALES

            ft.ResponsiveRow(
                controls=[

                    ft.Container(
                        content=create_card(
                            "Pedidos registrados",
                            ft.Icons.SHOPPING_BAG,
                            total_orders_text,
                            ft.Colors.BLUE
                        ),
                        col={"xs": 12, "sm": 6, "md": 3}
                    ),

                    ft.Container(
                        content=create_card(
                            "Ingresos acumulados",
                            ft.Icons.ACCOUNT_BALANCE_WALLET,
                            revenue_text,
                            ft.Colors.GREEN
                        ),
                        col={"xs": 12, "sm": 6, "md": 3}
                    ),

                    ft.Container(
                        content=create_card(
                            "Pedidos pendientes",
                            ft.Icons.HOURGLASS_EMPTY,
                            pending_text,
                            ft.Colors.ORANGE
                        ),
                        col={"xs": 12, "sm": 6, "md": 3}
                    ),

                    ft.Container(
                        content=create_card(
                            "Clientes registrados",
                            ft.Icons.PEOPLE,
                            customers_text,
                            ft.Colors.PURPLE
                        ),
                        col={"xs": 12, "sm": 6, "md": 3}
                    )

                ],

                spacing=15,
                run_spacing=15
            ),

            # ESTADÍSTICAS SECUNDARIAS

            ft.Container(
                padding=20,
                bgcolor=ft.Colors.WHITE,
                border_radius=12,

                content=ft.Column(
                    controls=[

                        ft.Text(
                            "Resumen de pedidos",
                            size=19,
                            weight=ft.FontWeight.BOLD
                        ),

                        ft.Row(
                            controls=[

                                ft.Column(
                                    controls=[
                                        ft.Text(
                                            "Entregados",
                                            color=ft.Colors.GREY_600
                                        ),
                                        delivered_text
                                    ],
                                    spacing=5,
                                    expand=True
                                ),

                                ft.VerticalDivider(),

                                ft.Column(
                                    controls=[
                                        ft.Text(
                                            "Cancelados",
                                            color=ft.Colors.GREY_600
                                        ),
                                        cancelled_text
                                    ],
                                    spacing=5,
                                    expand=True
                                )

                            ]
                        )

                    ],
                    spacing=15
                )
            ),

            # INGRESOS DEL MES

            ft.Container(
                padding=20,
                bgcolor=ft.Colors.WHITE,
                border_radius=12,

                content=ft.Column(
                    controls=[

                        ft.Text(
                            "Ingresos del mes actual",
                            color=ft.Colors.GREY_700,
                            size=15
                        ),

                        monthly_revenue_text

                    ],
                    spacing=8
                )
            ),

            # PEDIDOS RECIENTES

            ft.Text(
                "Pedidos recientes",
                size=21,
                weight=ft.FontWeight.BOLD
            ),

            ft.Container(
                padding=10,
                bgcolor=ft.Colors.WHITE,
                border_radius=12,

                content=ft.Column(
                    controls=[

                        ft.Column(
                            controls=[recent_table],
                            scroll=ft.ScrollMode.AUTO
                        )

                    ]
                )
            ),

            message

        ],

        spacing=18,
        scroll=ft.ScrollMode.AUTO,
        expand=True
    )
