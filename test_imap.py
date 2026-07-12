import app.models.account
import app.models.message

from app.services.imap_service import IMAPService
from app.services.message_service import MessageService

HOST = "imap.gmail.com"
EMAIL = "duty22@gmail.com"
PASSWORD = "otuu jffh gjjv eqew"

messages = IMAPService.fetch_last_messages(
    HOST,
    EMAIL,
    PASSWORD,
    limit=20
)

MessageService.save_messages(
    account_id=1,
    messages=messages
)

print("Mesajlar SQLite'a kaydedildi.")