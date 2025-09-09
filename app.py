from fastapi import FastAPI, BackgroundTasks, HTTPException
from database import SessionLocal, engine, Base
from models import GmailAccount, Order
from schemas import GmailConnect, IncomingEmail, CreateOrder
from processor import process_incoming
import datetime

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Support Email Agent (Modular)")

@app.post("/connect_gmail")
def connect_gmail(payload: GmailConnect):
    db = SessionLocal()
    existing = db.query(GmailAccount).filter(GmailAccount.user_email == payload.user_email).first()
    if existing:
        db.close()
        raise HTTPException(status_code=400, detail="Account already connected")
    acct = GmailAccount(user_email=payload.user_email, credentials_json="")
    db.add(acct); db.commit(); db.close()
    return {"status": "ok"}

@app.post("/disconnect_gmail")
def disconnect_gmail(payload: GmailConnect):
    db = SessionLocal()
    acct = db.query(GmailAccount).filter(GmailAccount.user_email == payload.user_email).first()
    if not acct:
        db.close()
        raise HTTPException(status_code=404, detail="Account not found")
    db.delete(acct); db.commit(); db.close()
    return {"status": "ok"}

@app.post("/incoming_email")
def incoming_email(payload: IncomingEmail, background: BackgroundTasks):
    db = SessionLocal()
    acct = db.query(GmailAccount).filter(GmailAccount.user_email == payload.gmail_account_email).first()
    if not acct:
        db.close()
        raise HTTPException(status_code=404, detail="Gmail account not found")
    incoming = {"subject": payload.subject, "from": payload.from_email, "body": payload.body}
    background.add_task(process_incoming, db, acct, incoming)
    return {"status": "queued"}

@app.post("/create_order")
def create_order(payload: CreateOrder):
    db = SessionLocal()
    if db.query(Order).filter(Order.order_id == payload.order_id).first():
        db.close()
        raise HTTPException(status_code=400, detail="Order exists")
    o = Order(order_id=payload.order_id)
    db.add(o); db.commit(); db.close()
    return {"status": "ok", "order_id": payload.order_id}

@app.get("/status")
def status():
    return {"uptime": datetime.datetime.utcnow().isoformat()}
