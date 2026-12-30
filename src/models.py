import pandas as pd
from sqlalchemy import Column, Integer, String, DATE, DECIMAL, ForeignKey, CheckConstraint, insert
from sqlalchemy.orm import declarative_base, Session
from pandas import DataFrame

Base = declarative_base()


class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(Integer, primary_key=True)
    customer_name = Column(String(100), nullable=False)
    email = Column(String(50), nullable=True)


class Product(Base):
    __tablename__ = "products"

    product_id = Column(Integer, primary_key=True)
    flavor = Column(String(100), nullable=False)
    fillings = Column(String(255), nullable=True)


class Status(Base):
    __tablename__ = "status"

    status_id = Column(Integer, primary_key=True)
    status_name = Column(String(20), nullable=False)


class Order(Base):
    __tablename__ = "orders"

    order_id = Column(Integer, primary_key=True)
    order_date = Column(DATE, nullable=True)
    amount = Column(DECIMAL(10, 2), nullable=False)
    recommended_by = Column(String(100), nullable=True)
    persons = Column(Integer, nullable=False)

    customer_id = Column(
        Integer,
        ForeignKey("customers.customer_id"),
        nullable=False
    )
    

    product_id = Column(
        Integer,
        ForeignKey("products.product_id"),
        nullable=False
    )

    status_id = Column(
        Integer,
        ForeignKey("status.status_id"),
        nullable=False
    )
    
    __table_args__ = (
        CheckConstraint("amount >= 0", name="check_amount_positive"),
        CheckConstraint("persons > 0", name="check_persons_positive"),
    )
    
class DatabaseLoader:

    def exist_client(
    self,
    customer: str,
    email: str,
    session: Session
    ):

        # Si tenemos email, buscar por email
        if email:
            return session.query(Customer).filter(
                Customer.email == email
            ).first()

        
        return session.query(Customer).filter(
            Customer.customer_name == customer,
            Customer.email.is_(None)
        ).first()


    def exist_product(
        self,
        flavor: str,
        fillings: str,
        session: Session
    ):

        return session.query(Product).filter(
            Product.flavor == flavor,
            Product.fillings == fillings
        ).first()

    def load_status(self, session):

        statuses = {
            1: "PENDIENTE",
            2: "ENTREGADO",
            3: "CANCELADO"
        }

        for status_id, status_name in statuses.items():

            status = session.get(Status, status_id)

            if not status:
                session.add(
                    Status(
                        status_id=status_id,
                        status_name=status_name
                    )
                )

        session.commit()

    def excel_to_sql(
        self,
        df: DataFrame,
        session: Session
    ):

        for sheet_name, v in df.items():

            for _, row in v.iterrows():

                # -------------------------
                # CUSTOMER
                # -------------------------

                customer = str(row['CLIENTE']).strip().title()

                email = row['Email']

                if (
                    email is None
                    or str(email).strip().lower() in ('', 'nan', 'unknown')
                ):
                    email = None
                else:
                    email = str(email).strip().lower()

                client = self.exist_client(
                    customer,
                    email,
                    session
                )

                if not client:

                    client = Customer(
                        customer_name=customer,
                        email=email
                    )

                    session.add(client)
                    session.flush()

                customer_id = client.customer_id


                # -------------------------
                # PRODUCT
                # -------------------------

                flavor = str(row['SABOR']).strip().title()
                fillings = str(row['RELLENOS']).strip().title()

                product = self.exist_product(
                    flavor,
                    fillings,
                    session
                )

                if not product:

                    product = Product(
                        flavor=flavor,
                        fillings=fillings
                    )

                    session.add(product)
                    session.flush()

                product_id = product.product_id


                # -------------------------
                # ORDER
                # -------------------------

                order_date = pd.to_datetime(
                row['FECHA'],
                errors='coerce'
                )

                if pd.isna(order_date):
                    order_date = None
                else:
                    order_date = order_date.date()
                    
                amount = float(row['MONTO'])
                persons = int(row['PERSONAS'])

                referral = str(
                    row['Referrals']
                ).strip().title()

                status_id = int(row['Status_id'])


                order = Order(
                    order_date=order_date,
                    amount=amount,
                    recommended_by=referral,
                    persons=persons,
                    customer_id=customer_id,
                    product_id=product_id,
                    status_id=status_id
                )

                session.add(order)


        session.commit()