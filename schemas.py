from pydantic import BaseModel
from typing import Optional

class GmailConnect(BaseModel):
    user_email: str

class IncomingEmail(BaseModel):
    gmail_account_email: str
    message_id: Optional[str] = None
    subject: Optional[str] = None
    from_email: Optional[str] = None
    body: str

class CreateOrder(BaseModel):
    order_id: str
