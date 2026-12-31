
import flet as ft

from src.database import SessionLocal
from src.models import Customer, Product, Order, Status


def orders_view(page: ft.Page):

    # =========================================
    # FILTROS
    # =========================================

    search_field = ft.TextField(
        label="Buscar cliente",
        hint_text="Nombre del cliente...",
        prefix_icon=ft.Icons.SEARCH,
        width=280
    )

    status_filter = ft.Dropdown(
        label="Filtrar por estado",
        width=220,
        options=[
            ft.DropdownOption(
                key="all",
                text="Todos los pedidos"
            )
        ],
        value="all"
    )

    message = ft.Text(size=14)

    # =========================================
    # TABLA
    # =========================================

    orders_table = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("ID")),
            ft.DataColumn(ft.Text("Fecha")),
            ft.DataColumn(ft.Text("Cliente")),
            ft.DataColumn(ft.Text("Producto")),
            ft.DataColumn(ft.Text("Monto")),
            ft.DataColumn(ft.Text("Personas")),
            ft.DataColumn(ft.Text("Estado")),
            ft.DataColumn(ft.Text("Acción")),
        ],
        rows=[],
        column_spacing=20
    )

    # =========================================
    # CARGAR ESTADOS
    # =========================================

    def load_statuses():

        with SessionLocal() as session:

            statuses = (
                session.query(Status)
                .order_by(Status.status_id)
                .all()
            )

            status_filter.options = [
                ft.DropdownOption(
                    key="all",
                    text="Todos los pedidos"
                )
            ] + [
                ft.DropdownOption(
                    key=str(status.status_id),
                    text=status.status_name
                )
                for status in statuses
            ]

    # =========================================
    # ACTUALIZAR ESTADO
    # =========================================

    def update_status(order_id, dropdown):

        try:

            new_status_id = int(dropdown.value)

            with SessionLocal() as session:

                order = session.get(Order, order_id)

                if not order:
                    message.value = "El pedido ya no existe."
                    message.color = ft.Colors.RED
                    page.update()
                    return

                status = session.get(Status, new_status_id)

                if not status:
                    message.value = "Estado no válido."
                    message.color = ft.Colors.RED
                    page.update()
                    return

                order.status_id = new_status_id

                session.commit()

            message.value = (
                f"Pedido #{order_id} actualizado correctamente."
            )
            message.color = ft.Colors.GREEN

            load_orders()

        except Exception as error:

            print("ERROR AL ACTUALIZAR PEDIDO:")
            print(repr(error))

            message.value = "No se pudo actualizar el pedido."
            message.color = ft.Colors.RED

        page.update()

    # =========================================
    # CARGAR PEDIDOS
    # =========================================

    def load_orders(e=None):

        try:

            with SessionLocal() as session:

                query = (
                    session.query(Order, Customer, Product, Status)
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
                )

                # Buscar por cliente
                search = (
                    search_field.value or ""
                ).strip()

                if search:

                    query = query.filter(
                        Customer.customer_name.ilike(
                            f"%{search}%"
                        )
                    )

                # Filtrar por estado
                if (
                    status_filter.value
                    and status_filter.value != "all"
                ):

                    query = query.filter(
                        Order.status_id == int(
                            status_filter.value
                        )
                    )

                results = (
                    query
                    .order_by(Order.order_date.desc())
                    .all()
                )

                rows = []

                for order, customer, product, status in results:

                    status_dropdown = ft.Dropdown(
                        width=145,
                        value=str(status.status_id),
                        options=[
                            ft.DropdownOption(
                                key=str(status_option.status_id),
                                text=status_option.status_name
                            )
                            for status_option in session.query(Status)
                            .order_by(Status.status_id)
                            .all()
                        ]
                    )

                    save_button = ft.IconButton(
                        icon=ft.Icons.SAVE,
                        tooltip="Guardar estado",
                        on_click=lambda e,
                        oid=order.order_id,
                        dropdown=status_dropdown:
                            update_status(oid, dropdown)
                    )

                    rows.append(

                        ft.DataRow(
                            cells=[

                                ft.DataCell(
                                    ft.Text(str(order.order_id))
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
                                    ft.Text(
                                        f"{product.flavor} - "
                                        f"{product.fillings or 'Sin relleno'}"
                                    )
                                ),

                                ft.DataCell(
                                    ft.Text(f"${order.amount:,.2f}")
                                ),

                                ft.DataCell(
                                    ft.Text(str(order.persons))
                                ),

                                ft.DataCell(status_dropdown),

                                ft.DataCell(save_button)

                            ]
                        )
                    )

                orders_table.rows = rows

                message.value = (
                    f"{len(results)} pedido(s) encontrado(s)."
                )

                message.color = ft.Colors.GREY_600

        except Exception as error:

            print("ERROR AL CARGAR PEDIDOS:")
            print(repr(error))

            message.value = "Error al consultar los pedidos."
            message.color = ft.Colors.RED

        page.update()

    # =========================================
    # INICIALIZACIÓN
    # =========================================

    load_statuses()
    load_orders()

    # =========================================
    # INTERFAZ
    # =========================================

    return ft.Column(

        controls=[

            ft.Text(
                "Gestión de pedidos",
                size=28,
                weight=ft.FontWeight.BOLD
            ),

            ft.Text(
                "Consulta y administra los pedidos de LikeADream.",
                color=ft.Colors.GREY_600
            ),

            ft.Divider(),

            # FILTROS

            ft.Row(
                controls=[
                    search_field,
                    status_filter,

                    ft.Button(
                        "Buscar",
                        icon=ft.Icons.SEARCH,
                        on_click=load_orders
                    ),

                    ft.IconButton(
                        icon=ft.Icons.REFRESH,
                        tooltip="Actualizar",
                        on_click=lambda e: load_orders()
                    )
                ],
                wrap=True
            ),

            message,

            # TABLA

            ft.Container(
                content=ft.Column(
                    controls=[orders_table],
                    scroll=ft.ScrollMode.AUTO
                ),
                expand=True
            )

        ],

        spacing=15,
        expand=True,
        scroll=ft.ScrollMode.AUTO
    )
