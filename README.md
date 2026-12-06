# MailAdapter

A lightweight, typed Python library for integrating email functionality into synchronous and asynchronous applications.

MailAdapter abstracts email protocol operations and connection management while maintaining explicit configuration and predictable execution behavior.

## Features

- Synchronous and asynchronous IMAP clients.
- Email retrieval and composable search criteria.
- Automatic date normalization.
- Predefined and custom server configurations.
- Implicit TLS and STARTTLS support.
- Automatic connection lifecycle management.
- Structured exception handling.
- Strict, fail-fast connection establishment.

## Installation

```bash
pip install mailadapter
```

For development releases:

```bash
pip install --pre mailadapter
```

Requires Python 3.11 or later.

## Quick Start

### Synchronous Client

```python
import os

from mailadapter import IMAPClient, IMAPServers

client = IMAPClient(
    server=IMAPServers.GMAIL,
    username=os.environ["EMAIL_USERNAME"],
    password=os.environ["EMAIL_PASSWORD"],
)

emails = client.fetch_all_emails()

for email in emails:
    print(email["Subject"])
```

### Asynchronous Client

```python
import asyncio
import os

from mailadapter import AsyncIMAPClient, IMAPServers


async def main():
    client = AsyncIMAPClient(
        server=IMAPServers.GMAIL,
        username=os.environ["EMAIL_USERNAME"],
        password=os.environ["EMAIL_PASSWORD"],
    )

    emails = await client.fetch_all_emails()

    for email in emails:
        print(email["Subject"])


asyncio.run(main())
```

Asynchronous operations are thread-backed using `asyncio.to_thread()`. Cancellation does not terminate an already-running blocking operation.

## Email Retrieval

```python
client.fetch_all_emails()
client.fetch_unread()
client.fetch_emails_by_sender("sender@example.com")
client.fetch_emails_by_date("2026-12-01")

client.fetch_emails_by_date_range(
    start="2026-12-01",
    end="2027-01-01",
)
```

Multiple search criteria can be combined:

```python
from mailadapter import SearchCriteria

emails = client.fetch(
    SearchCriteria(
        sender="sender@example.com",
        subject="Invoice",
        since="2026-12-01",
        unread=True,
    )
)
```

Fetched messages are returned as standard-library `EmailMessage` objects. Retrieval does not mark messages as read.

Date filters accept strings, `date` and `datetime` objects. Date ranges are start-inclusive and end-exclusive. ISO 8601 date strings are recommended.

## Server Configuration

MailAdapter includes presets for common email providers, including Gmail, Outlook, Microsoft 365, Yahoo, iCloud, GMX and others.

Custom servers can be configured explicitly:

```python
from mailadapter import ServerConfig, TLSMode

server = ServerConfig(
    host="mail.example.com",
    port=993,
    tls=TLSMode.IMPLICIT,
)
```

Supported encryption modes:

| Mode | Description |
|---|---|
| `TLSMode.IMPLICIT` | TLS encryption from connection establishment. |
| `TLSMode.STARTTLS` | Explicit TLS upgrade before authentication. |

Some providers require application-specific passwords or OAuth2. The current implementation supports username-and-password authentication.

## Connection Policy

MailAdapter follows a strict, fail-fast connection policy.

Connections are established exclusively according to the supplied configuration. The library does not perform:

- Automatic server or port discovery.
- Fallback to alternative connection settings.
- Fallback between TLS modes.
- Fallback to unencrypted connections.
- Automatic authentication strategy switching.
- Automatic connection retries.

Failed operations raise exceptions rather than silently attempting alternative configurations.

TLS negotiation must succeed before authentication is attempted.

Each retrieval operation manages its own connection lifecycle internally. Configuration, retry strategies and recovery mechanisms remain the responsibility of the consuming application.

**MailAdapter abstracts protocol mechanics, not configuration decisions.**

## Exception Handling

MailAdapter provides a common exception hierarchy rooted in `MailAdapterError`.

```python
from mailadapter import (
    MailAdapterError,
    AuthenticationError,
    EmailConnectionError,
)

try:
    emails = client.fetch_all_emails()

except AuthenticationError:
    print("Authentication failed")

except EmailConnectionError:
    print("Connection failed")

except MailAdapterError as exc:
    print(f"Email operation failed: {exc}")
```

Underlying protocol exceptions are preserved through exception chaining where applicable.

## Project Status

MailAdapter is currently under active development. The initial release focuses on IMAP retrieval. SMTP and additional authentication mechanisms are planned for subsequent releases.

## Roadmap

### v0.1.0 — IMAP Foundation

- Synchronous and asynchronous IMAP clients.
- Search criteria and email filtering.
- Date normalization.
- Provider presets.
- TLS configuration.
- Structured exception handling.

### v0.2.0 — Email Operations

- Synchronous and asynchronous SMTP clients.
- Attachment management.
- Extended mailbox operations.

### v0.3.0 — Extended Functionality

- OAuth2 authentication.
- Optional connection reuse.
- Advanced search expressions.
- Expanded provider support.

### v1.0.0 — Stable Release

- Stable public API.
- Comprehensive documentation.
- Expanded integration testing.
- Defined compatibility guarantees.

## Development

```bash
git clone https://github.com/KarstCoding/mailadapter.git
cd mailadapter

python -m venv .venv
```

Activate the virtual environment and install the package in editable mode:

```bash
python -m pip install -e .
```

## Contributing

Contributions, bug reports and feature requests are welcome.

MailAdapter prioritizes explicit interfaces, readability, maintainability and predictable behavior over unnecessary abstraction.

See [CONTRIBUTING.md](CONTRIBUTING.md) and the [Architecture Decision Records](docs/adr/) for further information.

## License

MailAdapter is distributed under the [MIT License](LICENSE).

Developed and maintained by [KarstCoding](https://karstcoding.com).
Docs: (https://karstcoding.com/open-source/mailadapter)