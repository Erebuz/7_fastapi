import bcrypt


def hash_psw(password: str) -> str:
    pas = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(pas, salt)
    return hashed.decode("utf-8")

def check_psw(psw_1: str, psw_2: str) -> bool:
    return bcrypt.checkpw(psw_1.encode('utf-8'), psw_2.encode('utf-8'))