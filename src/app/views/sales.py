
from datetime import date
from decimal import Decimal, InvalidOperation

import flet as ft

from src.database import SessionLocal
from src.models import Customer, Product, Order, Status


def sales_view(page: ft.Page):

    # =========================================
    # CONFIGURACIÓN VISUAL
    # =========================================

    is_dark = page.theme_mode == ft.ThemeMode.DARK

    card_color = "#242430" if is_dark else "#FFFFFF"
    text_color = "#F5F5F7" if is_dark else "#454545"
    secondary_color = "#AAAAAF" if is_dark else "#888888"
    border_color = "#353541" if is_dark else "#EEEEEE"

    primary_color = "#A64D79"

    # =========================================
    # FORMULARIO
    # =========================================

    customer_dropdown = ft.Dropdown(
        label="Cliente",
        hint_text="Selecciona un cliente",
        width=350,
        options=[],
    )

    product_dropdown = ft.Dropdown(
        label="Producto",
        hint_text="Selecciona un producto",
        width=350,
        options=[],
    )

    date_field = ft.TextField(
        label="Fecha de venta",
        value=date.today().isoformat(),
        width=350,
        hint_text="AAAA-MM-DD",
    )

    delivery_date_field = ft.TextField(
        label="Fecha de entrega",
        width=350,
        hint_text="AAAA-MM-DD (opcional)",
    )

    amount_field = ft.TextField(
        label="Monto ($)",
        keyboard_type=ft.KeyboardType.NUMBER,
        width=350,
    )

    persons_field = ft.TextField(
        label="Número de personas",
        keyboard_type=ft.KeyboardType.NUMBER,
        width=350,
    )

    referral_field = ft.TextField(
        label="Recomendado por",
        width=350,
    )

    status_dropdown = ft.Dropdown(
        label="Estado",
        width=350,
        options=[],
    )

    message = ft.Text(
        size=14,
        weight=ft.FontWeight.W_500,
    )

    # =========================================
    # BOTÓN DE REGISTRO
    # =========================================

    register_button = ft.Button(
        "Registrar venta",
        icon=ft.Icons.ADD_SHOPPING_CART,
        width=350,
    )

    # =========================================
    # HISTORIAL
    # =========================================

    sales_table = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("ID")),
            ft.DataColumn(ft.Text("Fecha venta")),
            ft.DataColumn(ft.Text("Fecha entrega")),
            ft.DataColumn(ft.Text("Cliente")),
            ft.DataColumn(ft.Text("Producto")),
            ft.DataColumn(ft.Text("Monto")),
            ft.DataColumn(ft.Text("Personas")),
            ft.DataColumn(ft.Text("Estado")),
        ],
        rows=[],
        column_spacing=20,
    )

    # =========================================
    # MOSTRAR MENSAJES
    # =========================================

    def show_message(text, color):

        message.value = text
        message.color = color

        page.update()

    # =========================================
    # CARGAR OPCIONES
    # =========================================

    def load_options():

        with SessionLocal() as session:

            customers = (
                session.query(Customer)
                .order_by(Customer.customer_name)
                .all()
            )

            products = (
                session.query(Product)
                .order_by(Product.flavor)
                .all()
            )

            statuses = (
                session.query(Status)
                .order_by(Status.status_id)
                .all()
            )

            customer_dropdown.options = [
                ft.DropdownOption(
                    key=str(customer.customer_id),
                    text=customer.customer_name,
                )
                for customer in customers
            ]

            product_dropdown.options = [
                ft.DropdownOption(
                    key=str(product.product_id),
                    text=(
                        f"{product.flavor} - "
                        f"{product.fillings or 'Sin relleno'}"
                    ),
                )
                for product in products
            ]

            status_dropdown.options = [
                ft.DropdownOption(
                    key=str(status.status_id),
                    text=status.status_name,
                )
                for status in statuses
            ]

            pending = next(
                (
                    status
                    for status in statuses
                    if status.status_name.upper() == "PENDIENTE"
                ),
                None,
            )

            status_dropdown.value = (
                str(pending.status_id)
                if pending
                else None
            )

    # =========================================
    # CARGAR HISTORIAL
    # =========================================

    def load_sales():

        with SessionLocal() as session:

            results = (
                session.query(Order, Customer, Product, Status)
                .join(
                    Customer,
                    Order.customer_id == Customer.customer_id,
                )
                .join(
                    Product,
                    Order.product_id == Product.product_id,
                )
                .join(
                    Status,
                    Order.status_id == Status.status_id,
                )
                .order_by(Order.order_id.desc())
                .all()
            )

            sales_table.rows = [

                ft.DataRow(
                    cells=[
                        ft.DataCell(
                            ft.Text(str(order.order_id))
                        ),

                        ft.DataCell(
                            ft.Text(
                                str(order.order_date)
                                if order.order_date
                                else "-"
                            )
                        ),

                        ft.DataCell(
                            ft.Text(
                                str(order.delivery_date)
                                if order.delivery_date
                                else "-"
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
                                f"${Decimal(str(order.amount)):,.2f}"
                            )
                        ),

                        ft.DataCell(
                            ft.Text(str(order.persons))
                        ),

                        ft.DataCell(
                            ft.Text(status.status_name)
                        ),
                    ]
                )

                for order, customer, product, status in results
            ]

    # =========================================
    # LIMPIAR FORMULARIO
    # =========================================

    def clear_form():

        customer_dropdown.value = None
        product_dropdown.value = None

        date_field.value = date.today().isoformat()
        delivery_date_field.value = ""

        amount_field.value = ""
        persons_field.value = ""
        referral_field.value = ""

        load_options()

    # =========================================
    # VALIDAR DATOS
    # =========================================

    def validate_form():

        if not all([
            customer_dropdown.value,
            product_dropdown.value,
            date_field.value,
            amount_field.value,
            persons_field.value,
            status_dropdown.value,
        ]):

            raise ValueError(
                "Completa todos los campos obligatorios."
            )

        # Fecha de venta

        try:
            sale_date = date.fromisoformat(
                date_field.value.strip()
            )
        except ValueError:
            raise ValueError(
                "La fecha de venta no es válida. Usa AAAA-MM-DD."
            )

        # Fecha de entrega (opcional)

        delivery_date = None

        if delivery_date_field.value.strip():

            try:
                delivery_date = date.fromisoformat(
                    delivery_date_field.value.strip()
                )
            except ValueError:
                raise ValueError(
                    "La fecha de entrega no es válida. Usa AAAA-MM-DD."
                )

            if delivery_date < sale_date:
                raise ValueError(
                    "La entrega no puede ser anterior a la venta."
                )

        # Monto

        try:

            amount = Decimal(
                amount_field.value.strip()
            )

            if not amount.is_finite() or amount < 0:
                raise ValueError(
                    "El monto debe ser un número igual o mayor que cero."
                )

            rounded_amount = amount.quantize(
                Decimal("0.01")
            )

            if amount != rounded_amount:
                raise ValueError(
                    "El monto no puede tener más de dos decimales."
                )

            amount = rounded_amount

        except InvalidOperation:
            raise ValueError(
                "El monto ingresado no es válido."
            )

        # Personas

        try:

            persons = int(persons_field.value.strip())

            if persons <= 0:
                raise ValueError(
                    "El número de personas debe ser mayor que cero."
                )

        except ValueError:
            raise ValueError(
                "Ingresa un número entero de personas mayor que cero."
            )

        # Identificadores

        try:

            customer_id = int(customer_dropdown.value)
            product_id = int(product_dropdown.value)
            status_id = int(status_dropdown.value)

        except (ValueError, TypeError):
            raise ValueError(
                "Selecciona un cliente, producto y estado válidos."
            )

        return {
            "sale_date": sale_date,
            "delivery_date": delivery_date,
            "amount": amount,
            "persons": persons,
            "customer_id": customer_id,
            "product_id": product_id,
            "status_id": status_id,
        }

    # =========================================
    # REGISTRAR VENTA
    # =========================================

    def register_sale(e):

        if register_button.disabled:
            return

        register_button.disabled = True

        message.value = "Registrando venta..."
        message.color = secondary_color

        page.update()

        try:

            data = validate_form()

            with SessionLocal() as session:

                # Comprobar que las relaciones existen

                customer = session.get(
                    Customer,
                    data["customer_id"],
                )

                product = session.get(
                    Product,
                    data["product_id"],
                )

                status = session.get(
                    Status,
                    data["status_id"],
                )

                if not customer:
                    raise ValueError(
                        "El cliente seleccionado ya no existe."
                    )

                if not product:
                    raise ValueError(
                        "El producto seleccionado ya no existe."
                    )

                if not status:
                    raise ValueError(
                        "El estado seleccionado ya no existe."
                    )

                # Crear pedido

                new_sale = Order(
                    order_date=data["sale_date"],
                    delivery_date=data["delivery_date"],
                    amount=data["amount"],
                    recommended_by=(
                        referral_field.value.strip() or None
                    ),
                    persons=data["persons"],
                    customer_id=data["customer_id"],
                    product_id=data["product_id"],
                    status_id=data["status_id"],
                )

                session.add(new_sale)

                session.commit()

            # Actualizar interfaz

            clear_form()
            load_sales()

            message.value = (
                "¡Venta registrada correctamente!"
            )

            message.color = ft.Colors.GREEN

        except ValueError as error:

            message.value = str(error)
            message.color = ft.Colors.RED

        except InvalidOperation:

            message.value = (
                "El monto ingresado no es válido."
            )

            message.color = ft.Colors.RED

        except Exception as error:

            print("ERROR AL REGISTRAR VENTA:")
            print(repr(error))

            message.value = (
                "No fue posible registrar la venta. "
                "Revisa la conexión y los datos."
            )

            message.color = ft.Colors.RED

        finally:

            register_button.disabled = False

            page.update()

    register_button.on_click = register_sale

    # =========================================
    # INICIALIZACIÓN
    # =========================================

    try:

        load_options()
        load_sales()

    except Exception as error:

        print("ERROR AL CARGAR VENTAS:")
        print(repr(error))

        message.value = (
            "No fue posible cargar la información."
        )

        message.color = ft.Colors.RED

    # =========================================
    # INTERFAZ
    # =========================================

    return ft.Column(

        controls=[

            ft.Text(
                "Gestión de ventas",
                size=28,
                weight=ft.FontWeight.BOLD,
                color=text_color,
            ),

            ft.Text(
                "Registra y consulta las ventas de LikeADream.",
                color=secondary_color,
            ),

            ft.Divider(color=border_color),

            # FORMULARIO

            ft.Container(
                padding=20,
                border_radius=12,
                bgcolor=card_color,

                content=ft.Column(
                    controls=[

                        ft.Text(
                            "Registrar nueva venta",
                            size=20,
                            weight=ft.FontWeight.BOLD,
                            color=text_color,
                        ),

                        customer_dropdown,
                        product_dropdown,
                        date_field,
                        delivery_date_field,
                        amount_field,
                        persons_field,
                        referral_field,
                        status_dropdown,

                        register_button,

                        message,
                    ],

                    spacing=15,

                    horizontal_alignment=(
                        ft.CrossAxisAlignment.CENTER
                    ),
                ),
            ),

            ft.Divider(color=border_color),

            # HISTORIAL

            ft.Text(
                "Historial de ventas",
                size=22,
                weight=ft.FontWeight.BOLD,
                color=text_color,
            ),

            ft.Container(
                padding=10,
                border_radius=12,
                bgcolor=card_color,

                content=ft.Column(
                    controls=[sales_table],
                    scroll=ft.ScrollMode.AUTO,
                ),
            ),
        ],

        spacing=15,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )
