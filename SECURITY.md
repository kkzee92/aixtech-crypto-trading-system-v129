# Security Policy (v129)

## Supported Versions
Only the latest paper-only research versions are maintained for security enhancements.

## Reporting a Vulnerability
Please open a private issue or contact the maintainer. Do not disclose secrets or live credentials.

## Key Practices
- Never commit secrets. Use environment variables or vaults.
- Rotate HMAC keys and any demo keys immediately in production-like research.
- Review redaction patterns regularly for new secret formats.
- Paper-only by design; no live trading paths.

See docs/ARCHITECTURE.md for full zero-trust design.
