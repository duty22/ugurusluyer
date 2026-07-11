from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Text
from app.database.db import Base


class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)

    account_id = Column(Integer, ForeignKey("mail_accounts.id"))

    uid = Column(String(100), unique=True)

    sender = Column(String(255))
    recipient = Column(String(255))

    subject = Column(String(500))

    body_preview = Column(Text)

    received_date = Column(String(100))

    folder = Column(String(100), default="INBOX")

    is_read = Column(Boolean, default=False)