from pydantic import BaseModel


class ShortenRequest(BaseModel):
    url: str
    custom_code: str | None = None


class ShortenResponse(BaseModel):
    short_url: str
    code: str
