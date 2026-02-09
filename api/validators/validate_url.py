from urllib.parse import urlparse
from fastapi import HTTPException


def validate_url(url: str) -> None:
    parsed = urlparse(url)

    if parsed.scheme not in {"http", "https"}:
        raise HTTPException(
            status_code=422,
            detail="URL must start with http:// or https://"
            )

    if not parsed.netloc:
        raise HTTPException(status_code=422, detail="URL must contain a host")
