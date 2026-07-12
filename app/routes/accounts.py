from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from app.services.account_service import AccountService

router = APIRouter()

templates = Jinja2Templates(directory="app/templates")


@router.get("/accounts")
async def accounts(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="accounts.html",
        context={
            "request": request,
            "title": "Mail Hesabı Ekle"
        }
    )


@router.post("/accounts")
async def save_account(
    email: str = Form(...),
    provider: str = Form(...),
    password: str = Form(...)
):

    AccountService.add(
        email,
        provider,
        password
    )

    return RedirectResponse(
        url="/accounts/list",
        status_code=303
    )


@router.get("/accounts/list")
async def account_list(request: Request):

    accounts = AccountService.get_all()

    return templates.TemplateResponse(
        request=request,
        name="account_list.html",
        context={
            "request": request,
            "title": "Mail Hesapları",
            "accounts": accounts
        }
    )


@router.get("/accounts/delete/{account_id}")
async def delete_account(account_id: int):

    AccountService.delete(account_id)

    return RedirectResponse(
        url="/accounts/list",
        status_code=303
    )
from app.services.imap_service import IMAPService
from app.services.message_service import MessageService
from app.services.account_service import AccountService
@router.post("/accounts/{account_id}/sync")
async def sync_account(account_id: int):

    account = AccountService.get_by_id(account_id)

    if not account:
        return RedirectResponse("/accounts/list", status_code=303)

    messages = IMAPService.sync_account(account)

    MessageService.save_messages(
        account.id,
        messages
    )

    return RedirectResponse(
        "/messages",
        status_code=303
    )