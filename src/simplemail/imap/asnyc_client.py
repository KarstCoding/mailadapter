import asyncio

from datetime import date, datetime
from email.message import EmailMessage

from ._base import _BaseIMAPClient
from .search import SearchCriteria






class AsyncIMAPClient(_BaseIMAPClient):
    def __init__(self, server, username, password):
        super().__init__(server, username, password)


    async def fetch(self, criteria: SearchCriteria) -> list[EmailMessage]:
        return await asyncio.to_thread(self._imap_fetch, *criteria.build())


    async def fetch_all_emails(self) -> list[EmailMessage]:
        return await self.fetch(SearchCriteria())
    

    async def fetch_emails_by_date(self, since: str | date | datetime) -> list[EmailMessage]:
        return await self.fetch(
            SearchCriteria(since=since)
        )


    async def fetch_emails_by_date_range(self, start: str | date | datetime, end: str | date | datetime) -> list[EmailMessage]:
        return await self.fetch(
            SearchCriteria(
                since=start,
                before=end
            )
        )
    

    async def fetch_emails_by_sender(self, sender: str) -> list[EmailMessage]:
        return await self.fetch(
            SearchCriteria(sender=sender)
        )


    async def fetch_unread(self) -> list[EmailMessage]:
        return await self.fetch(SearchCriteria(unread=True))