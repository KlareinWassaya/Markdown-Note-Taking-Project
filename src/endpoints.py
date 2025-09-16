from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.config.definitions import ROOT_PATH, SERVICE_NAME
from src.middleware.error_handler import ErrorHandlerMiddleware
from src.routes import (
    auth,
    backup,
    folder,
    grammar_check,
    markdown,
    note,
    summary,
    tag,
    user,
)

app = FastAPI(
    title=f"{SERVICE_NAME} APIs",
    openapi_url=ROOT_PATH + "/openapi.json",
    redoc_url=ROOT_PATH + "/redoc",
    docs_url=ROOT_PATH + "/docs",
    swagger_ui_oauth2_redirect_url=ROOT_PATH + "/docs/oauth2-redirect",
)

origins = ["*"]

app.add_middleware(ErrorHandlerMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(user.router)
app.include_router(note.router)
app.include_router(markdown.router)
app.include_router(folder.router)
app.include_router(tag.router)
app.include_router(grammar_check.router)
app.include_router(summary.router)
app.include_router(backup.router)
