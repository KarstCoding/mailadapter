class MailAdapterError(Exception):
    """Base exception for all mailadapter errors."""



# ----- Client
class EmailClientError(MailAdapterError):
    '''Base exception for email client operations.'''


class EmailConnectionError(EmailClientError):
    '''Failed to establish or maintain a connection.'''


class AuthenticationError(EmailClientError):
    '''Authentication with the email server failed.'''




# ----- IMAP
class IMAPError(EmailClientError):
    '''Base exception for IMAP operations.'''


class MailboxError(IMAPError):
    '''Mailbox selection or management failed.'''


class SearchError(IMAPError):
    '''Email search failed.'''


class FetchError(IMAPError):
    '''Email retrieval failed.'''




# ----- SMTP
class SMTPError(EmailClientError):
    '''Base exception for SMTP operations.'''


class SendError(SMTPError):
    '''Email transmission failed.'''