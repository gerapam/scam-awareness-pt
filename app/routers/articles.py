from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter(prefix="/articles", tags=["articles"])
templates = Jinja2Templates(directory="templates")


@router.get("/")
async def list_articles(request: Request):
    # TODO: query articles table, order by published_at desc
    articles = []
    return templates.TemplateResponse(
        "articles/list.html", {"request": request, "articles": articles}
    )


@router.get("/{slug}")
async def view_article(request: Request, slug: str):
    # TODO: fetch article by slug, render disclaimer footnotes for tagged entities
    return templates.TemplateResponse(
        "articles/detail.html", {"request": request, "slug": slug}
    )
