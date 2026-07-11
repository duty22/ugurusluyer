from app.utils.security import encrypt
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

        account = MailAccount(
            email=email,
            provider=provider,
            encrypted_password=encrypt(password),
            active=True
        )

        db.add(account)
        db.commit()
        db.close()


    @staticmethod
    def delete(account_id):

        db = SessionLocal()

        account = db.query(MailAccount).filter(
            MailAccount.id == account_id
        ).first()

        if account:
            db.delete(account)
            db.commit()

        db.close()


    @staticmethod
    def get_by_id(account_id):

        db = SessionLocal()

        account = db.query(MailAccount).filter(
            MailAccount.id == account_id
        ).first()

        db.close()

        return account


    @staticmethod
    def update(account_id, email, provider, password):

        db = SessionLocal()

        account = db.query(MailAccount).filter(
            MailAccount.id == account_id
        ).first()

        if account:
            account.email = email
            account.provider = provider
            account.encrypted_password = password

            db.commit()

        db.close()