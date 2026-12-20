# Security Policy

## Supported versions

Only the latest patch edition is supported and present in the repository root.

| Version | Supported |
| --- | --- |
| 0.0.1.22 | Yes |
| older patch editions | No (available only in Git history) |

## Reporting a vulnerability

This is a static, offline-friendly site and local Python skill; it has no server, database, user accounts, or API keys. Security issues that could still matter include:

- script injection or unsafe HTML rendering in generated pages;
- a dependency or build script that could execute untrusted code;
- accidental exposure of private paths, credentials, or personal data.

Please **do not open a public issue** for a security report. Use GitHub's private vulnerability reporting on the repository's **Security** tab (Security Advisories), or contact the maintainer privately through GitHub. Include a description, affected file or page, reproduction steps, and impact.

We will acknowledge the report as soon as practical, investigate, and coordinate a fix before public disclosure. Please do not include personal data, exploit payloads against third-party services, or confidential material in your report.
