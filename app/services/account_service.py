from app.services.crypto_service import CryptoService
from app.database.db import SessionLocal
from app.models.account import MailAccount


class AccountService:

    @staticmethod
    def get_all():

        db = SessionLocal()

        accounts = db.query(MailAccount).all()

        db.close()

        return accounts

    @staticmethod
    def add(email, provider, password):

        db = SessionLocal()

        imap_server = None
        imap_port = None
        smtp_server = None
        smtp_port = None

        if provider == "Gmail":
            imap_server = "imap.gmail.com"
            imap_port = 993
            smtp_server = "smtp.gmail.com"
            smtp_port = 465

        elif provider == "Yahoo":
            imap_server = "imap.mail.yahoo.com"
            imap_port = 993
            smtp_server = "smtp.mail.yahoo.com"
            smtp_port = 465

        elif provider == "Outlook":
            imap_server = "outlook.office365.com"
            imap_port = 993
            smtp_server = "smtp.office365.com"
            smtp_port = 587

        account = MailAccount(
            email=email,
            provider=provider,
            imap_server=imap_server,
            imap_port=imap_port,
            smtp_server=smtp_server,
            smtp_port=smtp_port,
            encrypted_password=CryptoService.encrypt(password),
            active=True
        )

        db.add(account)
        db.commit()
        db.close()

    @staticmethod
    def delete(account_id):

        db = SessionLocal()

        account = (
            db.query(MailAccount)
            .filter(MailAccount.id == account_id)
            .first()
        )

        if account:
            db.delete(account)
            db.commit()

        db.close()

    @staticmethod
    def get_by_id(account_id):

        db = SessionLocal()

        account = (
            db.query(MailAccount)
            .filter(MailAccount.id == account_id)
            .first()
        )

        db.close()

        return account

    @staticmethod
    def update(account_id, email, provider, password):

        db = SessionLocal()

        account = (
            db.query(MailAccount)
            .filter(MailAccount.id == account_id)
            .first()
        )

        if account:

            account.email = email
            account.provider = provider
            account.encrypted_password = CryptoService.encrypt(password)

            db.commit()

        db.close()