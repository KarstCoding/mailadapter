# mailadapter

A lightweight, typed Python library for interacting with email servers through IMAP and SMTP.

mailadapter provides explicit synchronous and asynchronous interfaces, abstracting protocol mechanics and connection management while maintaining predictable execution behavior.

## Features

- Synchronous and asynchronous IMAP clients.
- Email retrieval and filtering.
- Composable search criteria.
- Automatic date normalization.
- Predefined email server configurations.
- Custom server configuration.
- Implicit TLS and STARTTLS support.
- Automatic connection lifecycle management.
- Structured exception hierarchy.
- Type-annotated public API.
- Strict, fail-fast connection establishment.

## Installation

```bash
pip install mailadapter
```

**Requirements:** Python 3.11 or later.

## Quick Start

### Synchronous Client

```python
from mailadapter import IMAPClient, IMAPServers

client = IMAPClient(
    server=IMAPServers.GMAIL,
    username="user@gmail.com",
    password="app-password",
)

emails = client.fetch_all_emails()

for email in emails:
    print(email["Subject"])
```

### Asynchronous Client

```python
import asyncio

from mailadapter import AsyncIMAPClient, IMAPServers


async def main():
    client = AsyncIMAPClient(
        server=IMAPServers.GMAIL,
        username="user@gmail.com",
        password="app-password",
    )

    emails = await client.fetch_all_emails()

    for email in emails:
        print(email["Subject"])


asyncio.run(main())
```

Asynchronous clients execute blocking protocol operations in worker threads using `asyncio.to_thread()`, allowing applications to perform email operations without blocking the event loop.

## Fetching Emails

mailadapter provides convenience methods for common retrieval operations.

```python
# Fetch all emails
client.fetch_all_emails()

# Fetch unread emails
client.fetch_unread()

# Fetch emails from a specific sender
client.fetch_emails_by_sender("sender@example.com")

# Fetch emails received on or after a date
client.fetch_emails_by_date("2026-12-01")

# Fetch emails within a date range
client.fetch_emails_by_date_range(
    start="2026-12-01",
    end="2027-01-01",
)
```

All corresponding asynchronous methods expose equivalent signatures and can be awaited.

### Advanced Search

Multiple search criteria can be combined using `SearchCriteria`.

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

Search criteria are combined using the IMAP protocol's implicit logical AND operation.

### Date Normalization

Date-based search methods accept strings, `datetime.date` objects and `datetime.datetime` objects.

```python
from datetime import date

client.fetch_emails_by_date("2026-12-01")

client.fetch_emails_by_date("01.12.2026")

client.fetch_emails_by_date(date(2026, 12, 1))
```

Dates are normalized internally to the format required by IMAP.

For unambiguous date interpretation, ISO 8601 (`YYYY-MM-DD`) is recommended.

Date ranges follow IMAP semantics: the start date is inclusive and the end date is exclusive.

### Email Objects

Fetched emails are returned as standard-library `email.message.EmailMessage` objects.

```python
for email in client.fetch_all_emails():
    print(email["From"])
    print(email["To"])
    print(email["Subject"])
    print(email["Date"])

    body = email.get_body(
        preferencelist=("plain", "html")
    )

    if body is not None:
        print(body.get_content())
```

Email retrieval is non-destructive and does not mark messages as read.

## Server Configuration

### Provider Presets

mailadapter provides predefined configurations for common email providers.

```python
from mailadapter import IMAPServers

server = IMAPServers.GMAIL
```

Available presets include:

| Provider | Constant |
|---|---|
| Gmail | `IMAPServers.GMAIL` |
| Outlook | `IMAPServers.OUTLOOK` |
| Microsoft 365 | `IMAPServers.MICROSOFT365` |
| Yahoo | `IMAPServers.YAHOO` |
| iCloud | `IMAPServers.ICLOUD` |
| AOL | `IMAPServers.AOL` |
| GMX | `IMAPServers.GMX` |
| WEB.DE | `IMAPServers.WEBDE` |
| T-Online | `IMAPServers.T_ONLINE` |
| Zoho | `IMAPServers.ZOHO` |
| Fastmail | `IMAPServers.FASTMAIL` |
| Mail.com | `IMAPServers.MAILCOM` |

Provider presets contain predefined hostnames, ports and TLS modes. They do not perform automatic server discovery or guarantee authentication compatibility.

### Custom Server Configuration

Custom email servers can be configured explicitly.

```python
from mailadapter import (
    IMAPClient,
    ServerConfig,
    TLSMode,
)

server = ServerConfig(
    host="mail.example.com",
    port=993,
    tls=TLSMode.IMPLICIT,
)

client = IMAPClient(
    server=server,
    username="user@example.com",
    password="password",
)
```

### TLS Modes

| Mode | Description |
|---|---|
| `TLSMode.IMPLICIT` | Establishes an encrypted connection immediately. |
| `TLSMode.STARTTLS` | Establishes a connection and explicitly upgrades it to TLS before authentication. |

mailadapter verifies TLS certificates using Python's standard SSL context.

## Connection Policy

### Explicit Configuration and Fail-Fast Behavior

mailadapter follows a strict, fail-fast connection policy.

The library establishes connections using the configuration provided by the consumer. It does not attempt to discover, infer, correct or replace connection settings.

Specifically, mailadapter does not perform:

- Automatic server discovery.
- Automatic port detection.
- Fallback to alternative servers or ports.
- Fallback between TLS modes.
- Fallback to unencrypted connections.
- Automatic authentication strategy switching.
- Automatic connection retries.

If connection establishment, TLS negotiation, authentication or mailbox selection fails, the operation terminates and raises an appropriate exception.

Authentication is never attempted if the configured TLS negotiation fails.

Retry strategies, alternative configurations and recovery mechanisms are the responsibility of the consuming application.

Provider presets are convenience configurations and do not alter this policy.

**mailadapter abstracts protocol mechanics, not configuration decisions.**

### Connection Lifecycle

Connections are managed internally through context managers.

Each retrieval operation establishes its own connection, performs the requested operation and releases the connection resources.

Consumers do not need to manage connection contexts manually.

Independent connections also prevent concurrent asynchronous retrieval operations from sharing mutable connection state.

## Authentication

mailadapter's initial implementation supports username-and-password authentication.

Depending on the email provider, an application-specific password may be required. Providers that require OAuth2 exclusively are not supported by password-based authentication.

Correct server configuration does not guarantee that a provider permits the selected authentication mechanism.

OAuth2 support is planned for a future release.

Credentials should be supplied through environment variables, secret managers or other appropriate configuration mechanisms. Credentials should never be committed to source control.

## Exception Handling

mailadapter exposes a structured exception hierarchy, allowing consumers to handle failures at different levels of granularity.

```text
MailAdapterError
└── EmailClientError
    ├── EmailConnectionError
    ├── AuthenticationError
    ├── IMAPError
    │   ├── MailboxError
    │   ├── SearchError
    │   └── FetchError
    └── SMTPError
        └── SendError
```

Example:

```python
from mailadapter import (
    MailAdapterError,
    AuthenticationError,
    EmailConnectionError,
    FetchError,
)

try:
    emails = client.fetch_all_emails()

except AuthenticationError:
    print("Authentication failed")

except EmailConnectionError:
    print("Connection failed")

except FetchError:
    print("Email retrieval failed")

except MailAdapterError as exc:
    print(f"Email operation failed: {exc}")
```

Underlying protocol exceptions are preserved through exception chaining where applicable.

## Asynchronous Execution

mailadapter provides explicit asynchronous interfaces backed by synchronous protocol implementations.

Asynchronous execution is thread-based rather than a native asynchronous protocol implementation.

Cancelling an asynchronous operation does not forcibly terminate an already-running blocking operation in its worker thread.

Consumers should configure appropriate connection timeouts and concurrency limits.

## Design Principles

mailadapter prioritizes:

- Correctness and predictable behavior.
- Explicit interfaces over implicit behavior.
- Readability and maintainability.
- Static type safety.
- Minimal external dependencies.
- Separation of protocol logic and public interfaces.
- Security-conscious connection management.
- Architectural simplicity.

Synchronous and asynchronous public interfaces are intentionally defined separately. Shared protocol logic is centralized internally, while public API consistency is maintained through automated testing.

Architectural decisions and their rationale are documented in the project's Architecture Decision Records.

## Project Status

mailadapter is currently in early development.

The initial release focuses on IMAP retrieval and establishes the foundation for subsequent email operations.

## Roadmap

### v0.1.0 — IMAP Foundation

- Synchronous IMAP client.
- Asynchronous IMAP client.
- Search criteria and email filtering.
- Date normalization.
- Provider presets.
- TLS configuration.
- Structured exception handling.

### v0.2.0 — Email Operations

- SMTP client.
- Asynchronous SMTP client.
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

Clone the repository and install the package in editable mode.

```bash
git clone <repository-url>
cd simplemail

python -m venv .venv

python -m pip install -e .
```

Activate the virtual environment before installing the package.

Install development dependencies:

```bash
python -m pip install pytest pytest-cov ruff mypy
```

Run the test suite:

```bash
python -m pytest
```

Run linting and static type checking:

```bash
ruff check .
mypy src/
```

## Contributing

Contributions, bug reports and feature requests are welcome.

Contributors are encouraged to prioritize explicit implementations, maintainability and readability over unnecessary abstraction.

Please consult `CONTRIBUTING.md` and the Architecture Decision Records before proposing substantial architectural changes.

## Security

Security-related vulnerabilities should be reported according to the instructions provided in `SECURITY.md`.

Do not include credentials, authentication tokens or private email content in public issue reports.

## License

SimpleMail is distributed under the MIT License.

See `LICENSE` for details.