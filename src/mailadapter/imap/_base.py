import imaplib

from email import message_from_bytes
from email.message import EmailMessage
from email.policy import default

from .connection import IMAPConnection
from ..servers import ServerConfig

from ..exceptions import (
    SearchError,
    FetchError,
    EmailConnectionError,
)





class _BaseIMAPClient:
    def __init__(self, server: str | ServerConfig, username: str, password: str):
        self.server = (
            ServerConfig(server, 993)
            if isinstance(server, str)
            else server
        )

        self.username = username
        self.password = password


    def _imap(self) -> IMAPConnection:
        return IMAPConnection(
            server=self.server.host,
            port=self.server.port,
            username=self.username,
            password=self.password,
            tls=self.server.tls
        )


    def _imap_fetch(self, *criteria: str) -> list[EmailMessage]:
        emails: list[EmailMessage] = list()

        with self._imap() as imap:
            try:
                status, data = imap.search(None, *criteria)

            except (OSError, imaplib.IMAP4.abort) as exc:
                raise EmailConnectionError(
                    "Connection lost during IMAP search"
                ) from exc

            except imaplib.IMAP4.error as exc:
                raise SearchError("IMAP search failed") from exc

            if status != "OK":
                raise SearchError("IMAP search failed")

            for email_id in data[0].split():
                status, response = imap.fetch(email_id, '(BODY.PEEK[])')

                if status != 'OK':
                    raise SearchError("IMAP search failed")

                for item in response:
                    if isinstance(item, tuple):
                        emails.append(
                            message_from_bytes(
                                item[1],
                                policy=default
                            )
                        )

        return emails