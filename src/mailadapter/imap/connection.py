import imaplib
import ssl

from types import TracebackType

from ..exceptions import AuthenticationError, EmailConnectionError, MailboxError
from ..servers import TLSMode




class IMAPConnection:
    def __init__(self, *, server: str, port: int, username: str, password: str, tls: TLSMode=TLSMode.IMPLICIT, mailbox: str='INBOX', timeout: float=30.0):
        self.server = server
        self.port = port
        self.username = username
        self.password = password
        self.mailbox = mailbox
        self.tls = tls
        self.timeout = timeout

        self._connection: imaplib.IMAP4 | None = None


    def __enter__(self) -> imaplib.IMAP4:
        try:
            self._connect()
            self._authenticate()
            self._select_mailbox()

        except BaseException:
            self._disconnect()
            raise

        assert self._connection is not None

        return self._connection


    def __exit__(self, exc_type: type[BaseException] | None, exc: BaseException | None, traceback: TracebackType | None) -> None:
        self._disconnect()


    def _connect(self) -> None:
        ssl_context = ssl.create_default_context()

        try:
            match self.tls:
                case TLSMode.IMPLICIT:
                    self._connection = imaplib.IMAP4_SSL(
                        host=self.server,
                        port=self.port,
                        ssl_context=ssl_context,
                        timeout=self.timeout
                    )

                case TLSMode.STARTTLS:
                    self._connection = imaplib.IMAP4(
                        host=self.server,
                        port=self.port,
                        timeout=self.timeout
                    )
                    self._connection.starttls(ssl_context=ssl_context)

                case _:
                    raise EmailConnectionError(f'Unsupported TLS Mode {self.tls!r}')

        except (OSError, imaplib.IMAP4.error) as exc:
            raise EmailConnectionError(
                f'Failed to connect to {self.server}'
            ) from exc


    def _authenticate(self) -> None:
        assert self._connection is not None

        try: 
            self._connection.login(self.username, self.password)

        except (OSError, imaplib.IMAP4.abort) as exc:
            raise EmailConnectionError(
                'Connection lost during authentication'
            ) from exc

        except imaplib.IMAP4.error as exc:
            raise AuthenticationError(
                'IMAP Authentication failed'
            ) from exc


    def _select_mailbox(self) -> None:
        assert self._connection is not None
        
        try:
            status, _ = self._connection.select(self.mailbox, readonly=True)


        except (imaplib.IMAP4.abort, OSError) as exc:
            raise EmailConnectionError(
                'Connection lost during mailbox selection'
            ) from exc

        except imaplib.IMAP4.error as exc:
            raise MailboxError(
                f'Failed to select mailbox: {self.mailbox}'
            ) from exc

        if status != 'OK':
            raise MailboxError(
                f'Failed to select mailbox: {self.mailbox}'
            )


    def _disconnect(self) -> None:
        if self._connection is None:
            return

        try:
            self._connection.logout()

        except (imaplib.IMAP4.error, OSError):
            try:
                self._connection.shutdown()

            except OSError:
                pass

        finally:
            self._connection = None