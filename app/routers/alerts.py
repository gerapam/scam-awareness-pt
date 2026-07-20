from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter(prefix="/alerts", tags=["alerts"])
templates = Jinja2Templates(directory="templates")


@router.get("/")
async def list_alerts(request: Request):
    # TODO: query alerts table populated by CNCS/ASAE scraper job
    alerts = []
    return templates.TemplateResponse(
        "alerts/list.html", {"request": request, "alerts": alerts}
    )
