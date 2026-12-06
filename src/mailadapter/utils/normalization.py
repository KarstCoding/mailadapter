from datetime import datetime, date
from dateutil.parser import parse, ParserError





_MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']


def normalize_date(value: str | date | datetime) -> str:
    if isinstance(value, str):
        try:
            value = datetime.fromisoformat(value)

        except ValueError:
            try:
                value = parse(
                    value,
                    dayfirst=True,
                    fuzzy=False,
                )

            except (ParserError, OverflowError) as exc:
                raise ValueError(
                    f'Invalid date format: {value!r}'
                ) from exc

    if not isinstance(value, date):
        raise TypeError(
            f'Unsupported date type: {type(value).__name__}'
        )

    return f'{value.day:02d}-{_MONTHS[value.month - 1]}-{value.year:04d}'