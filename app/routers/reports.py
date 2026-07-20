from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter(prefix="/reports", tags=["reports"])
templates = Jinja2Templates(directory="templates")


@router.get("/")
async def list_reports(request: Request):
    # TODO: query approved reports only, hide submitter identity unless display_preference=identified
    reports = []
    return templates.TemplateResponse(
        "reports/list.html", {"request": request, "reports": reports}
    )


@router.post("/submit")
async def submit_report(request: Request):
    # TODO: require authenticated + verified user, save as status=pending
    return {"status": "received, pending moderation"}
