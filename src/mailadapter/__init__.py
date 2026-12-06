from .imap.client import IMAPClient
from .imap.async_client import AsyncIMAPClient
from .imap.search import SearchCriteria
from .servers import ServerConfig, SMTPServers, IMAPServers

from .exceptions import (
    MailAdapterError,
    EmailClientError,
    FetchError,
    EmailConnectionError,
    AuthenticationError,
    SendError,
    SearchError,
    MailboxError
)



__all__ = [
    'AsyncIMAPClient',
    'IMAPClient',

    'SearchCriteria',

    'MailAdapterError',
    'EmailClientError',
    'FetchError',
    'EmailConnectionError',
    'AuthenticationError',
    'SendError',
    'SearchError',
    'MailboxError',

    'ServerConfig', 
    'SMTPServers', 
    'IMAPServers'
]