from jose import jwt
from datetime import datetime, timedelta

SECRET = "SEGREDO_SUPER_FORTE"

def criar_token(data: dict):
    data_copy = data.copy()
    data_copy["exp"] = datetime.utcnow() + timedelta(hours=8)
    return jwt.encode(data_copy, SECRET, algorithm="HS256")