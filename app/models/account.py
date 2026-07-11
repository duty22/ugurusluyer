from sqlalchemy import Column, Integer, String, Boolean
from app.database.db import Base


class MailAccount(Base):
    __tablename__ = "mail_accounts"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(String(255), unique=True, nullable=False)
    provider = Column(String(50), nullable=False)

    # IMAP
    imap_server = Column(String(255), nullable=True)
    imap_port = Column(Integer, nullable=True)

    # SMTP
    smtp_server = Column(String(255), nullable=True)
    smtp_port = Column(Integer, nullable=True)

    # Şifre
    encrypted_password = Column(String(255), nullable=False)

    # Durum
    active = Column(Boolean, default=True)

    # Senkronizasyon bilgileri
    last_sync = Column(String(50), nullable=True)
    last_error = Column(String(255), nullable=True)