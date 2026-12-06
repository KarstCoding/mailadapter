from dataclasses import dataclass
from enum import StrEnum
from typing import Final


class TLSMode(StrEnum):
    IMPLICIT = 'implicit'
    STARTTLS = 'starttls'


@dataclass(frozen=True, slots=True)
class ServerConfig:
    host: str
    port: int
    tls: TLSMode = TLSMode.IMPLICIT

    def __post_init__(self) -> None:
        if not self.host.strip():
            raise ValueError('Server hostname cannot be empty')

        if not 1 <= self.port <= 65535:
            raise ValueError(f'Invalid port: {self.port}')

        if not isinstance(self.tls, TLSMode):
            raise ValueError(f'Invalid TLS mode: {self.tls!r}')


class IMAPServers:
    GMAIL: Final = ServerConfig('imap.gmail.com', 993)
    OUTLOOK: Final = ServerConfig('outlook.office365.com', 993)
    MICROSOFT365: Final = ServerConfig('outlook.office365.com', 993)
    YAHOO: Final = ServerConfig('imap.mail.yahoo.com', 993)
    ICLOUD: Final = ServerConfig('imap.mail.me.com', 993)
    AOL: Final = ServerConfig('imap.aol.com', 993)

    GMX: Final = ServerConfig('imap.gmx.net', 993)
    GMX_INT: Final = ServerConfig('imap.gmx.com', 993)
    WEBDE: Final = ServerConfig('imap.web.de', 993)
    T_ONLINE: Final = ServerConfig('secureimap.t-online.de', 993)

    ZOHO: Final = ServerConfig('imap.zoho.com', 993)
    FASTMAIL: Final = ServerConfig('imap.fastmail.com', 993)
    MAILCOM: Final = ServerConfig('imap.mail.com', 993)


class SMTPServers:
    GMAIL: Final = ServerConfig("smtp.gmail.com", 465)
    OUTLOOK: Final = ServerConfig(
        'smtp-mail.outlook.com', 587, TLSMode.STARTTLS
    )
    MICROSOFT365: Final = ServerConfig(
        'smtp.office365.com', 587, TLSMode.STARTTLS
    )
    YAHOO: Final = ServerConfig('smtp.mail.yahoo.com', 465)
    ICLOUD: Final = ServerConfig(
        'smtp.mail.me.com', 587, TLSMode.STARTTLS
    )
    AOL: Final = ServerConfig('smtp.aol.com', 465)

    GMX: Final = ServerConfig('mail.gmx.net', 465)
    GMX_INT: Final = ServerConfig('mail.gmx.com', 465)
    WEBDE: Final = ServerConfig('smtp.web.de', 465)
    T_ONLINE: Final = ServerConfig('securesmtp.t-online.de', 465)

    ZOHO: Final = ServerConfig('smtp.zoho.com', 465)
    FASTMAIL: Final = ServerConfig('smtp.fastmail.com', 465)
    MAILCOM: Final = ServerConfig(
        'smtp.mail.com', 587, TLSMode.STARTTLS
    )