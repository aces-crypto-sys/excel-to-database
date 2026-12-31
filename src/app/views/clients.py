
import flet as ft

from sqlalchemy import func

from src.database import SessionLocal
from src.models import Customer, Order


def clients_view(page: ft.Page):

    # =========================================
    # ESTADO
    # =========================================

    editing_customer_id = None

    # =========================================
    # CAMPOS
    # =========================================

    search_field = ft.TextField(
        label="Buscar cliente",
        hint_text="Nombre o correo electrónico...",
        prefix_icon=ft.Icons.SEARCH,
        expand=True
    )

    name_field = ft.TextField(
        label="Nombre completo",
        prefix_icon=ft.Icons.PERSON,
        expand=True
    )

    email_field = ft.TextField(
        label="Correo electrónico",
        prefix_icon=ft.Icons.EMAIL,
        expand=True
    )

    message = ft.Text(size=14)

    # =========================================
    # TABLA
    # =========================================

    clients_table = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("ID")),
            ft.DataColumn(ft.Text("Cliente")),
            ft.DataColumn(ft.Text("Correo")),
            ft.DataColumn(ft.Text("Pedidos")),
            ft.DataColumn(ft.Text("Acciones")),
        ],
        rows=[],
        column_spacing=25
    )

    # =========================================
    # LIMPIAR FORMULARIO
    # =========================================

    def clear_form():

        nonlocal editing_customer_id

        editing_customer_id = None

        name_field.value = ""
        email_field.value = ""

        save_button.text = "Registrar cliente"
        save_button.icon = ft.Icons.PERSON_ADD

        message.value = ""
        page.update()

    # =========================================
    # GUARDAR CLIENTE
    # =========================================

    def save_customer(e=None):

        nonlocal editing_customer_id

        customer_name = (
            name_field.value or ""
        ).strip()

        email = (
            email_field.value or ""
        ).strip().lower()

        if not customer_name:

            message.value = "El nombre del cliente es obligatorio."
            message.color = ft.Colors.RED
            page.update()
            return

        if len(customer_name) > 100:

            message.value = "El nombre no puede superar 100 caracteres."
            message.color = ft.Colors.RED
            page.update()
            return

        if len(email) > 50:

            message.value = "El correo no puede superar 50 caracteres."
            message.color = ft.Colors.RED
            page.update()
            return

        if email and (
            "@" not in email or "." not in email.split("@")[-1]
        ):

            message.value = "Introduce un correo electrónico válido."
            message.color = ft.Colors.RED
            page.update()
            return

        try:

            with SessionLocal() as session:

                # Evitar correos duplicados
                if email:

                    duplicate = (
                        session.query(Customer)
                        .filter(
                            func.lower(Customer.email) == email
                        )
                    )

                    if editing_customer_id:
                        duplicate = duplicate.filter(
                            Customer.customer_id != editing_customer_id
                        )

                    if duplicate.first():

                        message.value = (
                            "Ya existe un cliente con ese correo."
                        )
                        message.color = ft.Colors.RED
                        page.update()
                        return

                if editing_customer_id:

                    customer = session.get(
                        Customer,
                        editing_customer_id
                    )

                    if not customer:

                        message.value = "El cliente ya no existe."
                        message.color = ft.Colors.RED
                        page.update()
                        return

                    customer.customer_name = customer_name
                    customer.email = email or None

                    success_message = "Cliente actualizado correctamente."

                else:

                    customer = Customer(
                        customer_name=customer_name,
                        email=email or None
                    )

                    session.add(customer)

                    success_message = "Cliente registrado correctamente."

                session.commit()

            clear_form()

            message.value = success_message
            message.color = ft.Colors.GREEN

            load_clients()

        except Exception as error:

            print("ERROR AL GUARDAR CLIENTE:")
            print(repr(error))

            message.value = "No se pudo guardar el cliente."
            message.color = ft.Colors.RED

        page.update()

    # =========================================
    # EDITAR CLIENTE
    # =========================================

    def edit_customer(customer_id):

        nonlocal editing_customer_id

        try:

            with SessionLocal() as session:

                customer = session.get(
                    Customer,
                    customer_id
                )

                if not customer:
                    message.value = "Cliente no encontrado."
                    message.color = ft.Colors.RED
                    page.update()
                    return

                editing_customer_id = customer.customer_id

                name_field.value = customer.customer_name
                email_field.value = customer.email or ""

                save_button.text = "Guardar cambios"
                save_button.icon = ft.Icons.SAVE

                message.value = (
                    f"Editando cliente #{customer_id}"
                )
                message.color = ft.Colors.BLUE

            page.update()

        except Exception as error:

            print("ERROR AL EDITAR CLIENTE:")
            print(repr(error))

            message.value = "No se pudo cargar el cliente."
            message.color = ft.Colors.RED

            page.update()

    # =========================================
    # ELIMINAR CLIENTE
    # =========================================

    def delete_customer(customer_id):

        try:

            with SessionLocal() as session:

                customer = session.get(
                    Customer,
                    customer_id
                )

                if not customer:

                    message.value = "El cliente ya no existe."
                    message.color = ft.Colors.RED
                    page.update()
                    return

                orders_count = (
                    session.query(Order)
                    .filter(
                        Order.customer_id == customer_id
                    )
                    .count()
                )

                if orders_count > 0:

                    message.value = (
                        f"No se puede eliminar: el cliente tiene "
                        f"{orders_count} pedido(s) registrado(s)."
                    )

                    message.color = ft.Colors.RED
                    page.update()
                    return

                session.delete(customer)
                session.commit()

            message.value = "Cliente eliminado correctamente."
            message.color = ft.Colors.GREEN

            load_clients()

        except Exception as error:

            print("ERROR AL ELIMINAR CLIENTE:")
            print(repr(error))

            message.value = "No se pudo eliminar el cliente."
            message.color = ft.Colors.RED

        page.update()

    # =========================================
    # CONFIRMAR ELIMINACIÓN
    # =========================================

    def confirm_delete(customer_id, customer_name):

        def close_dialog(e=None):

            page.pop_dialog()
            page.update()

        def confirm_action(e=None):

            page.pop_dialog()
            delete_customer(customer_id)

        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("Eliminar cliente"),
            content=ft.Text(
                f"¿Seguro que deseas eliminar a {customer_name}?"
            ),
            actions=[
                ft.TextButton(
                    "Cancelar",
                    on_click=close_dialog
                ),
                ft.TextButton(
                    "Eliminar",
                    on_click=confirm_action
                )
            ]
        )

        page.show_dialog(dialog)

    # =========================================
    # CARGAR CLIENTES
    # =========================================

    def load_clients(e=None):

        try:

            with SessionLocal() as session:

                query = (
                    session.query(
                        Customer,
                        func.count(Order.order_id).label(
                            "orders_count"
                        )
                    )
                    .outerjoin(
                        Order,
                        Customer.customer_id == Order.customer_id
                    )
                    .group_by(Customer.customer_id)
                )

                search = (
                    search_field.value or ""
                ).strip()

                if search:

                    query = query.filter(
                        (Customer.customer_name.ilike(
                            f"%{search}%"
                        )) |
                        (Customer.email.ilike(
                            f"%{search}%"
                        ))
                    )

                results = (
                    query
                    .order_by(Customer.customer_name.asc())
                    .all()
                )

                rows = []

                for customer, orders_count in results:

                    edit_button = ft.IconButton(
                        icon=ft.Icons.EDIT,
                        tooltip="Editar cliente",
                        on_click=lambda e,
                        cid=customer.customer_id:
                            edit_customer(cid)
                    )

                    delete_button = ft.IconButton(
                        icon=ft.Icons.DELETE_OUTLINE,
                        tooltip="Eliminar cliente",
                        icon_color=ft.Colors.RED,
                        on_click=lambda e,
                        cid=customer.customer_id,
                        cname=customer.customer_name:
                            confirm_delete(cid, cname)
                    )

                    actions = ft.Row(
                        controls=[
                            edit_button,
                            delete_button
                        ],
                        spacing=0
                    )

                    rows.append(

                        ft.DataRow(
                            cells=[

                                ft.DataCell(
                                    ft.Text(str(customer.customer_id))
                                ),

                                ft.DataCell(
                                    ft.Text(customer.customer_name)
                                ),

                                ft.DataCell(
                                    ft.Text(customer.email or "-")
                                ),

                                ft.DataCell(
                                    ft.Text(str(orders_count))
                                ),

                                ft.DataCell(actions)

                            ]
                        )
                    )

                clients_table.rows = rows

                message.value = (
                    f"{len(results)} cliente(s) encontrado(s)."
                )

                message.color = ft.Colors.GREY_600

        except Exception as error:

            print("ERROR AL CARGAR CLIENTES:")
            print(repr(error))

            message.value = "Error al consultar los clientes."
            message.color = ft.Colors.RED

        page.update()

    # =========================================
    # BOTONES
    # =========================================

    save_button = ft.Button(
        "Registrar cliente",
        icon=ft.Icons.PERSON_ADD,
        on_click=save_customer
    )

    cancel_button = ft.OutlinedButton(
        "Cancelar edición",
        on_click=lambda e: clear_form()
    )

    # =========================================
    # INICIALIZACIÓN
    # =========================================

    load_clients()

    # =========================================
    # INTERFAZ
    # =========================================

    return ft.Column(

        controls=[

            ft.Text(
                "Gestión de clientes",
                size=28,
                weight=ft.FontWeight.BOLD
            ),

            ft.Text(
                "Registra, consulta y administra los clientes de LikeADream.",
                color=ft.Colors.GREY_600
            ),

            ft.Divider(),

            # FORMULARIO

            ft.Container(
                content=ft.Column(
                    controls=[

                        ft.Text(
                            "Registrar cliente",
                            size=18,
                            weight=ft.FontWeight.BOLD
                        ),

                        ft.ResponsiveRow(
                            controls=[
                                ft.Container(
                                    content=name_field,
                                    col={"xs": 12, "md": 6}
                                ),
                                ft.Container(
                                    content=email_field,
                                    col={"xs": 12, "md": 6}
                                )
                            ]
                        ),

                        ft.Row(
                            controls=[
                                save_button,
                                cancel_button
                            ],
                            wrap=True
                        )

                    ],
                    spacing=12
                ),
                padding=20,
                bgcolor=ft.Colors.WHITE,
                border_radius=12
            ),

            ft.Divider(),

            # BÚSQUEDA

            ft.Row(
                controls=[

                    search_field,

                    ft.Button(
                        "Buscar",
                        icon=ft.Icons.SEARCH,
                        on_click=load_clients
                    ),

                    ft.IconButton(
                        icon=ft.Icons.REFRESH,
                        tooltip="Actualizar clientes",
                        on_click=lambda e: load_clients()
                    )

                ],
                wrap=True
            ),

            message,

            # TABLA

            ft.Container(
                content=ft.Column(
                    controls=[clients_table],
                    scroll=ft.ScrollMode.AUTO
                ),
                expand=True
            )

        ],

        spacing=15,
        expand=True,
        scroll=ft.ScrollMode.AUTO
    )
