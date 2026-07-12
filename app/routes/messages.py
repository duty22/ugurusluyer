from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse

from app.database.db import SessionLocal
from app.models.message import Message

router = APIRouter()

templates = Jinja2Templates(directory="app/templates")


@router.get("/messages")
async def messages(request: Request):

    db = SessionLocal()

    messages = (
        db.query(Message)
        .order_by(Message.received_date.desc())
        .all()
    )

    db.close()

    return templates.TemplateResponse(
        request=request,
        name="messages.html",
        context={
            "request": request,
            "messages": messages,
            "title": "Tek Gelen Kutusu"
        }
    )


@router.get("/messages/{message_id}")
async def message_detail(request: Request, message_id: int):

    db = SessionLocal()

    message = (
        db.query(Message)
        .filter(Message.id == message_id)
        .first()
    )

    if not message:
        db.close()
        return RedirectResponse("/messages", status_code=303)

    message.is_read = True
    db.commit()

    db.refresh(message)

    db.close()

    return templates.TemplateResponse(
        request=request,
        name="message_detail.html",
        context={
            "request": request,
            "message": message,
            "title": message.subject
        }
    )