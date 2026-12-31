import bcrypt

from .users import User


def check_login(
    session,
    username: str,
    password: str
) -> bool:

    user = session.query(User).filter_by(
        user_name=username
    ).first()

    if user is None:
        return False

    return bcrypt.checkpw(
        password.encode("utf-8"),
        user.password_hash.encode("utf-8")
    )