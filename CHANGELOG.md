# Changelog

## v1.0.0 — First stable extended edition (30 December 2026)

- Added a local browser dashboard with English, Persian and Simplified Chinese interface labels.
- Added a loopback-only Python HTTP server with Host/Origin checks, a fixed scan endpoint, request-size limits, a process lock and a subprocess timeout.
- Added Windows BAT launchers, Unix shell launchers and double-click macOS command launchers.
- Added optional Node.js, PHP and Rust launch adapters that reuse the single Python scanner implementation.
- Added detailed English, Persian and Simplified Chinese documentation.
- Added explicit authentication-flow and security/privacy documentation.
- Added dashboard security tests and a Python 3.9–3.13 cross-platform GitHub Actions matrix.
- Preserved the original research attribution, version references and community acknowledgements.
- Added source-accurate system architecture and scan-workflow diagrams to the multilingual README.
- Added automated XML/SVG validation for both architecture diagrams.
- Stable Release workflow now runs scanner and dashboard regression tests before publishing.
- GHCR publication is now gated on successful CI and checks out the exact tested commit.
- Release publication now waits for the full cross-platform Tests workflow to succeed.
- GHCR publication starts only after the stable GitHub Release succeeds and uses that exact release commit.
- Container examples now explicitly document which host files must be mounted for app.asar inspection.
- Declared the `umber-finch-check` console entry point so the documented `pip install .` / `umber-finch-check --help` workflow installs a working command.
