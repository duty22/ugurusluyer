from app.services.crypto_service import CryptoService
from imapclient import IMAPClient
import email
from email.header import decode_header
from bs4 import BeautifulSoup


class IMAPService:

    @staticmethod
    def test_connection(host, email_address, password):
        try:
            with IMAPClient(host, ssl=True) as server:
                server.login(email_address, password)
                server.logout()

            return True, "Bağlantı başarılı."

        except Exception as e:
            return False, str(e)

    @staticmethod
    def fetch_last_messages(host, email_address, password, limit=20):

        messages = []

        with IMAPClient(host, ssl=True) as server:

            server.login(email_address, password)

            server.select_folder("INBOX")

            uids = server.search()

            uids = uids[-limit:]

            response = server.fetch(uids, ["RFC822"])

            for uid, data in response.items():

                msg = email.message_from_bytes(data[b"RFC822"])

                subject = decode_header(msg.get("Subject", ""))[0][0]

                if isinstance(subject, bytes):
                    subject = subject.decode(errors="ignore")

                sender = msg.get("From", "")
                date = msg.get("Date", "")

                body = ""

                if msg.is_multipart():

                    for part in msg.walk():

                        content_type = part.get_content_type()
                        disposition = str(part.get("Content-Disposition"))

                        if "attachment" in disposition:
                            continue

                        if content_type == "text/plain":

                            try:
                                body = part.get_payload(decode=True).decode(
                                    part.get_content_charset() or "utf-8",
                                    errors="ignore"
                                )
                                break
                            except:
                                pass

                        elif content_type == "text/html" and not body:

                            try:
                                html = part.get_payload(decode=True).decode(
                                    part.get_content_charset() or "utf-8",
                                    errors="ignore"
                                )

                                body = BeautifulSoup(
                                    html,
                                    "html.parser"
                                ).get_text(
                                    separator="\n",
                                    strip=True
                                )

                            except:
                                pass

                else:

                    try:
                        body = msg.get_payload(decode=True).decode(
                            msg.get_content_charset() or "utf-8",
                            errors="ignore"
                        )

                    except:
                        body = ""

                messages.append(
                    {
                        "uid": str(uid),
                        "sender": sender,
                        "subject": subject,
                        "date": date,
                        "body": body[:5000]
                    }
                )

            server.logout()

        return messages

    @staticmethod
    def sync_account(account):

        return IMAPService.fetch_last_messages(
            host=account.imap_server,
            email_address=account.email,
            password=CryptoService.decrypt(account.encrypted_password),
            limit=50
        )