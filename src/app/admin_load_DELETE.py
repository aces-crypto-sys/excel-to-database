from users import User

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker


USERNAME = "Likeadream"
PASSWORD = "MBV8g9%98c"
ROLE = "admin"


DATABASE_URL = URL.create(
    drivername="postgresql",
    username="postgres",
    password="TdJ697/.W1£u",
    host="localhost",
    port=5432,
    database="likeadream_db"
)

print("Conectando a PostgreSQL...")

try:
    engine = create_engine(DATABASE_URL)

    Session = sessionmaker(bind=engine)
    session = Session()

    print("Conexión creada.")

    User.add_user(
        session=session,
        username=USERNAME,
        password=PASSWORD,
        current_user_role=ROLE
    )

    print("Usuario creado correctamente.")

except Exception as e:
    print("ERROR:")
    print(type(e).__name__)
    print(repr(e))

finally:
    try:
        session.close()
    except:
        pass