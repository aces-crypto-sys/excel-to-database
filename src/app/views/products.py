
import flet as ft

from sqlalchemy import func

from src.database import SessionLocal
from src.models import Product, Order


def products_view(page: ft.Page):

    # =========================================
    # ESTADO
    # =========================================

    editing_product_id = None

    # =========================================
    # CAMPOS
    # =========================================

    search_field = ft.TextField(
        label="Buscar producto",
        hint_text="Buscar por sabor o relleno...",
        prefix_icon=ft.Icons.SEARCH,
        expand=True
    )

    flavor_field = ft.TextField(
        label="Sabor",
        hint_text="Ej. Chocolate, Vainilla...",
        prefix_icon=ft.Icons.CAKE,
        expand=True
    )

    fillings_field = ft.TextField(
        label="Relleno",
        hint_text="Ej. Nutella, Fresas...",
        prefix_icon=ft.Icons.ICECREAM,
        expand=True
    )

    message = ft.Text(size=14)

    # =========================================
    # TABLA
    # =========================================

    products_table = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("ID")),
            ft.DataColumn(ft.Text("Sabor")),
            ft.DataColumn(ft.Text("Relleno")),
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

        nonlocal editing_product_id

        editing_product_id = None

        flavor_field.value = ""
        fillings_field.value = ""

        save_button.text = "Registrar producto"
        save_button.icon = ft.Icons.ADD

        page.update()

    # =========================================
    # GUARDAR PRODUCTO
    # =========================================

    def save_product(e=None):

        nonlocal editing_product_id

        flavor = (
            flavor_field.value or ""
        ).strip().title()

        fillings = (
            fillings_field.value or ""
        ).strip().title()

        if not flavor:

            message.value = "El sabor es obligatorio."
            message.color = ft.Colors.RED
            page.update()
            return

        if len(flavor) > 100:

            message.value = "El sabor no puede superar 100 caracteres."
            message.color = ft.Colors.RED
            page.update()
            return

        if len(fillings) > 255:

            message.value = "El relleno no puede superar 255 caracteres."
            message.color = ft.Colors.RED
            page.update()
            return

        try:

            with SessionLocal() as session:

                # Evitar productos duplicados
                duplicate_query = (
                    session.query(Product)
                    .filter(
                        func.lower(Product.flavor) == flavor.lower(),
                        func.lower(
                            func.coalesce(Product.fillings, "")
                        ) == fillings.lower()
                    )
                )

                if editing_product_id:

                    duplicate_query = duplicate_query.filter(
                        Product.product_id != editing_product_id
                    )

                if duplicate_query.first():

                    message.value = (
                        "Ya existe un producto con ese sabor y relleno."
                    )
                    message.color = ft.Colors.RED
                    page.update()
                    return

                if editing_product_id:

                    product = session.get(
                        Product,
                        editing_product_id
                    )

                    if not product:

                        message.value = "El producto ya no existe."
                        message.color = ft.Colors.RED
                        page.update()
                        return

                    product.flavor = flavor
                    product.fillings = fillings or None

                    success_message = (
                        "Producto actualizado correctamente."
                    )

                else:

                    product = Product(
                        flavor=flavor,
                        fillings=fillings or None
                    )

                    session.add(product)

                    success_message = (
                        "Producto registrado correctamente."
                    )

                session.commit()

            clear_form()

            message.value = success_message
            message.color = ft.Colors.GREEN

            load_products()

        except Exception as error:

            print("ERROR AL GUARDAR PRODUCTO:")
            print(repr(error))

            message.value = "No se pudo guardar el producto."
            message.color = ft.Colors.RED

        page.update()

    # =========================================
    # EDITAR PRODUCTO
    # =========================================

    def edit_product(product_id):

        nonlocal editing_product_id

        try:

            with SessionLocal() as session:

                product = session.get(
                    Product,
                    product_id
                )

                if not product:

                    message.value = "Producto no encontrado."
                    message.color = ft.Colors.RED
                    page.update()
                    return

                editing_product_id = product.product_id

                flavor_field.value = product.flavor
                fillings_field.value = product.fillings or ""

                save_button.text = "Guardar cambios"
                save_button.icon = ft.Icons.SAVE

                message.value = (
                    f"Editando producto #{product_id}"
                )
                message.color = ft.Colors.BLUE

            page.update()

        except Exception as error:

            print("ERROR AL EDITAR PRODUCTO:")
            print(repr(error))

            message.value = "No se pudo cargar el producto."
            message.color = ft.Colors.RED

            page.update()

    # =========================================
    # ELIMINAR PRODUCTO
    # =========================================

    def delete_product(product_id):

        try:

            with SessionLocal() as session:

                product = session.get(
                    Product,
                    product_id
                )

                if not product:

                    message.value = "El producto ya no existe."
                    message.color = ft.Colors.RED
                    page.update()
                    return

                orders_count = (
                    session.query(Order)
                    .filter(
                        Order.product_id == product_id
                    )
                    .count()
                )

                if orders_count > 0:

                    message.value = (
                        f"No se puede eliminar: el producto tiene "
                        f"{orders_count} pedido(s) asociado(s)."
                    )

                    message.color = ft.Colors.RED
                    page.update()
                    return

                session.delete(product)
                session.commit()

            message.value = "Producto eliminado correctamente."
            message.color = ft.Colors.GREEN

            load_products()

        except Exception as error:

            print("ERROR AL ELIMINAR PRODUCTO:")
            print(repr(error))

            message.value = "No se pudo eliminar el producto."
            message.color = ft.Colors.RED

        page.update()

    # =========================================
    # CONFIRMAR ELIMINACIÓN
    # =========================================

    def confirm_delete(product_id, product_name):

        def close_dialog(e=None):

            page.pop_dialog()
            page.update()

        def confirm_action(e=None):

            page.pop_dialog()
            delete_product(product_id)

        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("Eliminar producto"),
            content=ft.Text(
                f"¿Seguro que deseas eliminar {product_name}?"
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
    # CARGAR PRODUCTOS
    # =========================================

    def load_products(e=None):

        try:

            with SessionLocal() as session:

                query = (
                    session.query(
                        Product,
                        func.count(Order.order_id).label(
                            "orders_count"
                        )
                    )
                    .outerjoin(
                        Order,
                        Product.product_id == Order.product_id
                    )
                    .group_by(Product.product_id)
                )

                search = (
                    search_field.value or ""
                ).strip()

                if search:

                    query = query.filter(
                        Product.flavor.ilike(f"%{search}%") |
                        Product.fillings.ilike(f"%{search}%")
                    )

                results = (
                    query
                    .order_by(Product.flavor.asc())
                    .all()
                )

                rows = []

                for product, orders_count in results:

                    product_name = (
                        f"{product.flavor} - "
                        f"{product.fillings or 'Sin relleno'}"
                    )

                    edit_button = ft.IconButton(
                        icon=ft.Icons.EDIT,
                        tooltip="Editar producto",
                        on_click=lambda e,
                        pid=product.product_id:
                            edit_product(pid)
                    )

                    delete_button = ft.IconButton(
                        icon=ft.Icons.DELETE_OUTLINE,
                        tooltip="Eliminar producto",
                        icon_color=ft.Colors.RED,
                        on_click=lambda e,
                        pid=product.product_id,
                        pname=product_name:
                            confirm_delete(pid, pname)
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
                                    ft.Text(str(product.product_id))
                                ),

                                ft.DataCell(
                                    ft.Text(product.flavor)
                                ),

                                ft.DataCell(
                                    ft.Text(
                                        product.fillings or "Sin relleno"
                                    )
                                ),

                                ft.DataCell(
                                    ft.Text(str(orders_count))
                                ),

                                ft.DataCell(actions)

                            ]
                        )
                    )

                products_table.rows = rows

                message.value = (
                    f"{len(results)} producto(s) encontrado(s)."
                )

                message.color = ft.Colors.GREY_600

        except Exception as error:

            print("ERROR AL CARGAR PRODUCTOS:")
            print(repr(error))

            message.value = "Error al consultar los productos."
            message.color = ft.Colors.RED

        page.update()

    # =========================================
    # BOTONES
    # =========================================

    save_button = ft.Button(
        "Registrar producto",
        icon=ft.Icons.ADD,
        on_click=save_product
    )

    cancel_button = ft.OutlinedButton(
        "Cancelar edición",
        on_click=lambda e: clear_form()
    )

    # =========================================
    # INICIALIZACIÓN
    # =========================================

    load_products()

    # =========================================
    # INTERFAZ
    # =========================================

    return ft.Column(

        controls=[

            ft.Text(
                "Gestión de productos",
                size=28,
                weight=ft.FontWeight.BOLD
            ),

            ft.Text(
                "Administra los sabores y rellenos de LikeADream.",
                color=ft.Colors.GREY_600
            ),

            ft.Divider(),

            # FORMULARIO

            ft.Container(
                content=ft.Column(
                    controls=[

                        ft.Text(
                            "Registrar producto",
                            size=18,
                            weight=ft.FontWeight.BOLD
                        ),

                        ft.ResponsiveRow(
                            controls=[
                                ft.Container(
                                    content=flavor_field,
                                    col={"xs": 12, "md": 6}
                                ),
                                ft.Container(
                                    content=fillings_field,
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
                        on_click=load_products
                    ),

                    ft.IconButton(
                        icon=ft.Icons.REFRESH,
                        tooltip="Actualizar productos",
                        on_click=lambda e: load_products()
                    )

                ],
                wrap=True
            ),

            message,

            # TABLA

            ft.Container(
                content=ft.Column(
                    controls=[products_table],
                    scroll=ft.ScrollMode.AUTO
                ),
                expand=True
            )

        ],

        spacing=15,
        expand=True,
        scroll=ft.ScrollMode.AUTO
    )
