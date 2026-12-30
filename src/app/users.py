from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base, Session
import bcrypt


Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    user_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    user_name = Column(
        String(50),
        unique=True,
        nullable=False
    )

    password_hash = Column(
        String(100),
        nullable=False
    )

    @staticmethod
    def generate_hash(password: str) -> str:
        return bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

    @classmethod
    def add_user(
        cls,
        session: Session,
        username: str,
        password: str,
        current_user_role: str
    ):

        if current_user_role != "admin":
            raise PermissionError(
                "Solo un administrador puede agregar usuarios."
            )

        existing_user = session.query(cls).filter_by(
            user_name=username
        ).first()

        if existing_user:
            raise ValueError(
                "El nombre de usuario ya existe."
            )

        password_hash = cls.generate_hash(password)

        new_user = cls(
            user_name=username,
            password_hash=password_hash
        )

        session.add(new_user)
        session.commit()

        return new_user