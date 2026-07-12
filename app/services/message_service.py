from app.database.db import SessionLocal

# Önce modeller yüklensin
import app.models.account
import app.models.message

from app.models.message import Message


class MessageService:

    @staticmethod
    def save_messages(account_id, messages):

        db = SessionLocal()

        for mail in messages:

            exists = db.query(Message).filter(
                Message.uid == mail["uid"]
            ).first()

            if exists:
                continue

            message = Message(
                account_id=account_id,
                uid=mail["uid"],
                sender=mail["sender"],
                recipient="",
                subject=mail["subject"],
                body_preview=mail["body"],
                received_date=mail["date"],
                folder="INBOX",
                is_read=False
            )

            db.add(message)

        db.commit()
        db.close()