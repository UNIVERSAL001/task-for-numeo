from sqlalchemy import Column, Integer, String, Text, TIMESTAMP, func
from database import Base

class GmailAccount(Base):
    __tablename__ = "gmail_accounts"
    id = Column(Integer, primary_key=True)
    user_email = Column(String, unique=True, nullable=False)
    credentials_json = Column(Text, nullable=True)
    created_at = Column(TIMESTAMP, server_default=func.now())

class Order(Base):
    __tablename__ = "orders"
    order_id = Column(String, primary_key=True)
    status = Column(String, default="completed")
    created_at = Column(TIMESTAMP, server_default=func.now())

class RefundRequest(Base):
    __tablename__ = "refund_requests"
    id = Column(Integer, primary_key=True)
    order_id = Column(String, nullable=True)
    user_email = Column(String)
    status = Column(String, default="requested")
    created_at = Column(TIMESTAMP, server_default=func.now())

class RefundNotFound(Base):
    __tablename__ = "refund_not_found"
    id = Column(Integer, primary_key=True)
    user_email = Column(String)
    provided_order_id = Column(String, nullable=True)
    raw_message = Column(Text)
    created_at = Column(TIMESTAMP, server_default=func.now())

class UnhandledEmail(Base):
    __tablename__ = "unhandled_emails"
    id = Column(Integer, primary_key=True)
    user_email = Column(String)
    subject = Column(String)
    body = Column(Text)
    importance = Column(String, default="low")
    created_at = Column(TIMESTAMP, server_default=func.now())
