from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from routers import articles, reports, alerts

app = FastAPI(title="Scam Awareness Portugal")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

app.include_router(articles.router)
app.include_router(reports.router)
app.include_router(alerts.router)


@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        "home.html",
        {"request": request, "title": "Scam Awareness Portugal"},
    )
