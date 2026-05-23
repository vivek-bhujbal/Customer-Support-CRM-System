# pyright: reportMissingImports=false

from fastapi import FastAPI, Depends, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
import os

from .database import engine, get_db
from . import models, schemas, crud


# Create database tables
models.Base.metadata.create_all(bind=engine)


# Create FastAPI app
app = FastAPI()


# Get current app folder path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# Templates folder
templates = Jinja2Templates(
    directory=os.path.join(BASE_DIR, "templates")
)


# Static files folder (CSS/JS)
app.mount(
    "/static",
    StaticFiles(
        directory=os.path.join(BASE_DIR, "static")
    ),
    name="static"
)


# =====================================
# PAGE ROUTES
# =====================================

# Home page
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {"request": request}
    )


# Create ticket page
@app.get("/create")
def create_page(request: Request):
    return templates.TemplateResponse(
        request,
        "create.html",
        {"request": request}
    )


# Ticket detail page
@app.get("/detail/{ticket_id}")
def detail_page(
    request: Request,
    ticket_id: str
):
    return templates.TemplateResponse(
        request,
        "detail.html",
        {
            "request": request,
            "ticket_id": ticket_id
        }
    )


# =====================================
# API ROUTES
# =====================================

# Create new ticket
@app.post("/api/tickets")
def create_ticket(
    data: schemas.TicketCreate,
    db: Session = Depends(get_db)
):
    return crud.create_ticket(
        db,
        data
    )


# Get all tickets
@app.get("/api/tickets")
def list_tickets(
    status: str = None,
    search: str = None,
    db: Session = Depends(get_db)
):
    return crud.get_tickets(
        db,
        status,
        search
    )


# Get one ticket
@app.get("/api/tickets/{ticket_id}")
def get_ticket(
    ticket_id: str,
    db: Session = Depends(get_db)
):
    return crud.get_ticket(
        db,
        ticket_id
    )


# Update ticket
@app.put("/api/tickets/{ticket_id}")
def update_ticket(
    ticket_id: str,
    data: schemas.TicketUpdate,
    db: Session = Depends(get_db)
):
    return crud.update_ticket(
        db,
        ticket_id,
        data
    )