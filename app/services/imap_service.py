from imapclient import IMAPClient


class IMAPService:

    @staticmethod
    def test_connection(host, email, password):

        try:
            with IMAPClient(host, ssl=True) as server:
                server.login(email, password)
                server.logout()

            return True, "Bağlantı başarılı."

        except Exception as e:
            return False, str(e)