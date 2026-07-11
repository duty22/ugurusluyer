PROVIDERS = {
    "gmail": {
        "imap": "imap.gmail.com",
        "port": 993
    },
    "yahoo": {
        "imap": "imap.mail.yahoo.com",
        "port": 993
    },
    "outlook": {
        "imap": "outlook.office365.com",
        "port": 993
    }
}


def get_provider(email):

    domain = email.split("@")[1].lower()

    if "gmail" in domain:
        return PROVIDERS["gmail"]

    if "yahoo" in domain:
        return PROVIDERS["yahoo"]

    if "hotmail" in domain or "outlook" in domain or "live" in domain:
        return PROVIDERS["outlook"]

    return None