import logging
from fastapi import APIRouter, HTTPException
from fastapi.responses import RedirectResponse

from api.validators.validate_url import validate_url
from db.db import code_exists, get_url_by_code, insert_link, inc_clicks
from schemas.url import ShortenResponse, ShortenRequest
from utils.shortener import generate_code, normalize_custom_code


logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/shorten", response_model=ShortenResponse, status_code=201)
def shorten(req: ShortenRequest):
    logger.info("Shorten request received")
    validate_url(req.url)

    code = normalize_custom_code(
        req.custom_code
        ) if req.custom_code else generate_code()

    if code_exists(code):
        logger.warning("Code conflict: %s", code)
        raise HTTPException(status_code=409, detail="Code already exists")

    insert_link(code=code, url=req.url)

    logger.info("URL shortened: code=%s url=%s", code, req.url)

    return ShortenResponse(
        short_url=f"http://localhost:8000/{code}",
        code=code
        )


@router.get("/{code}")
def redirect(code: str):
    logger.info("Redirect request: code=%s", code)
    url = get_url_by_code(code)
    if url is None:
        logger.warning("Redirect failed, code not found: %s", code)
        raise HTTPException(status_code=404, detail="Not found")

    inc_clicks(code)
    logger.info("Redirect success: code=%s", code)
    return RedirectResponse(url=url, status_code=307)
