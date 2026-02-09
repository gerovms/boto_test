import secrets
import string
from fastapi import HTTPException

ALPHABET = string.ascii_letters + string.digits
MIN_LEN = 4
MAX_LEN = 32


def generate_code(length: int = 8) -> str:
    return "".join(secrets.choice(ALPHABET) for _ in range(length))


def normalize_custom_code(code: str) -> str:
    code = code.strip()

    if not (MIN_LEN <= len(code) <= MAX_LEN):
        raise HTTPException(
            status_code=422,
            detail="custom_code length is invalid"
            )

    if any(ch not in ALPHABET for ch in code):
        raise HTTPException(
            status_code=422,
            detail="custom_code contains invalid characters"
            )

    return code
