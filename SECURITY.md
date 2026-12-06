# Security Policy

## Reporting Vulnerabilities

If you discover a security vulnerability in MailAdapter, please report it privately through [GitHub Security Advisories](https://github.com/KarstCoding/mailadapter/security/advisories/new).

Please do not disclose security vulnerabilities, credentials or sensitive email content in public issues.

## Security Principles

MailAdapter follows a strict connection policy:

- TLS certificate verification is enabled.
- Authentication requires a successfully established encrypted connection.
- No fallback to unencrypted connections is permitted.
- No automatic connection retries or alternative connection strategies are performed.

Consumers are responsible for securely managing credentials and providing valid connection configurations.

## Supported Versions

MailAdapter is currently under active development. Security fixes are applied to the latest development version.

## Maintainer

[KarstCoding](https://karstcoding.com)