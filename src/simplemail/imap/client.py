from datetime import date, datetime
from email.message import EmailMessage

from ._base import _BaseIMAPClient
from .search import SearchCriteria






class IMAPClient(_BaseIMAPClient):
    def __init__(self, server, username, password):
        super().__init__(server, username, password)


    def fetch(self, criteria: SearchCriteria) -> list[EmailMessage]:
        return self._imap_fetch(*criteria.build())


    def fetch_all_emails(self) -> list[EmailMessage]:
        return self.fetch(SearchCriteria())
    

    def fetch_emails_by_date(self, since: str | date | datetime) -> list[EmailMessage]:
        return self.fetch(
            SearchCriteria(since=since)
        )


    def fetch_emails_by_date_range(self, start: str | date | datetime, end: str | date | datetime) -> list[EmailMessage]:
        return self.fetch(
            SearchCriteria(
                since=start,
                before=end
            )
        )
    

    def fetch_emails_by_sender(self, sender: str) -> list[EmailMessage]:
        return self.fetch(
            SearchCriteria(sender=sender)
        )


    def fetch_unread(self) -> list[EmailMessage]:
        return self.fetch(SearchCriteria(unread=True))



