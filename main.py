from app.routes.messages import router as messages_router
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.database.db import Base, engine

import app.models.user
import app.models.account
import app.models.message

from app.routes.auth import router as auth_router
from app.routes.dashboard import router as dashboard_router
from app.routes.accounts import router as accounts_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="MailCenter Pro")

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(auth_router)
app.include_router(dashboard_router)
app.include_router(accounts_router)
app.include_router(messages_router)