from datetime import date, datetime
from dataclasses import dataclass

from ..utils.normalization import normalize_date




@dataclass
class SearchCriteria:
    sender: str | None = None
    recipient: str | None = None
    subject: str | None = None
    since: str | date | datetime | None = None
    before: str | date | datetime | None = None
    unread: bool | None = None

    def build(self) -> tuple[str, ...]:
        criteria: list[str] = []

        if self.sender:
            criteria.extend(('FROM', self._quote(self.sender)))

        if self.recipient:
            criteria.extend(('TO', self._quote(self.recipient)))

        if self.subject:
            criteria.extend(('SUBJECT', self._quote(self.subject)))

        if self.since:
            criteria.extend(('SINCE', normalize_date(self.since)))

        if self.before:
            criteria.extend(('BEFORE', normalize_date(self.before)))

        if self.unread is not None:
            criteria.append('UNSEEN' if self.unread else 'SEEN')

        return tuple(criteria) if criteria else ('ALL',)


    @staticmethod
    def _quote(value: str) -> str:
        if any(char in value for char in ('\r', '\n', '\x00')):
            raise ValueError('Invalid search value')

        escaped = value.replace('\\', '\\\\').replace('"', '\\"')
        return f'"{escaped}"'