# Authentication and Request-Flow Analysis

## Executive finding

**There is no application authentication subsystem in this repository.** Umber Finch Check is a local read-only diagnostic. It does not authenticate a user to Anthropic or another identity provider, and it does not issue, store, refresh, validate or revoke application access tokens.

This document distinguishes the product's local evidence parsing from authentication activity that may have occurred inside Claude Desktop itself.

## 1. Components

| Component | Responsibility | Authentication relevance |
|---|---|---|
| umber_finch_check.py | Discovers local Claude Desktop locations, reads records/logs/app archives, parses LevelDB values and prints a verdict | No login, password, OAuth or token code |
| web_app.py | Optional local HTTP server; serves the dashboard and launches one fixed scanner process | No account/session model; loopback and origin checks are request restrictions, not user authentication |
| web/index.html | Local browser interface; language selection and scan button | No identity form, password field, token field, local storage or cookie-based session |
| run_windows.bat, run_unix.sh and web launchers | Start Python on supported platforms | No credential handling |
| Node/PHP/Rust launchers | Forward arguments to the one Python implementation | No credential handling |
| tests/ | Regression and local-server guard tests | Synthetic fixtures; no real user credentials |

## 2. End-to-end request flow

### Command-line mode

1. The operating system starts Python with umber_finch_check.py.
2. default_paths() selects the standard data, log and application archive paths for Windows, macOS or Linux.
3. The scanner reads local files. It does not open a network connection.
4. The scanner computes a verdict from the available local artefacts.
5. The report is written to standard output and an exit code is returned.

### Dashboard mode

1. The user starts web_app.py; by default it binds to 127.0.0.1:8765.
2. The browser requests GET /, and the server returns the bundled static HTML.
3. When the user presses **Run scan**, the page sends POST /api/scan to the same origin with an empty JSON object.
4. The handler validates the Host header and, when present, the Origin header. Only loopback hosts and the active local port are accepted.
5. The handler limits the request body to 1 KiB and accepts {} only. It does not accept arbitrary paths, command arguments, uploaded files or a user-selected executable.
6. A process lock prevents concurrent scans.
7. execute_scan() runs a fixed argument array containing the active Python executable and the repository's umber_finch_check.py, using subprocess.run(..., shell=False, timeout=120).
8. The handler returns the exit code and text report as JSON. The browser renders the report with textContent, not by interpreting it as HTML.

The web service does not provide a general-purpose command execution endpoint.

## 3. Credentials, identifiers and tokens

### Passwords and login credentials

There are no password inputs, password hashes, login endpoints, user tables, account-registration flows or credential-store integrations in this project.

### OAuth, API keys and bearer tokens

There is no OAuth/OIDC authorization-code flow, API key, Authorization: Bearer header, access-token issuance, refresh-token exchange, token introspection or revocation implementation.

### Local application state that could be mistaken for a token

- **Feature switch 4002574122:** switch_state() reads the fcache file, validates its header, decompresses its local payload and reports the last saved value. It is a cached feature-flag value, not a credential. Because Claude overwrites this cache, it is not a full historical record.
- **Umber Finch JSON records:** read_record() parses a JSON object and removes the __internal__ member. The scanner reports whether selected records contain data and prints only recognized timestamps from record values. It does not print all keys and values.
- **Glistening Summit LevelDB keys:** scan_storage() reads LevelDB table/log structures and finds the latest values of cai_glistening_summit.next and .last. summit_time() extracts a timestamp from the value. The value may also contain an account identifier, which the report deliberately does not print.
- **Claude Desktop logs:** the scanner extracts bounded matching log lines and version/date observations. It does not interpret log entries as bearer credentials or use them to sign in.

The presence of an account identifier in a local record does not make that identifier an authentication token. The code does not send it to an identity provider.

## 4. Network and trust boundaries

The scanner itself does not make outbound requests. The local dashboard does listen on a TCP loopback interface so the browser can connect to it; this is a local HTTP control surface, not a cloud service.

The loopback binding and Host/Origin checks reduce accidental network exposure and browser-based cross-origin requests. They do not authenticate the operating-system user and do not defend against malicious software already executing as that user. The dashboard should remain on loopback. Do not bind to 0.0.0.0, expose it via a reverse proxy, or publish it through a tunnel.

The project intentionally does not create a login/token system for this single-user, on-device workflow. If a future deployment changes the threat model to remote or multi-user access, that would require a separately designed authentication and authorization layer; it must not be inferred to exist today.

## 5. Evidence semantics

| Local artefact | Meaning in this scanner | What it does not prove |
|---|---|---|
| umber-finch.json | The app reached the permission/request stage | That the module ran or a report was sent |
| [umber-finch] worker forked | Module activation evidence | That the final report was accepted |
| umber-finch-2.json | Later activation/attestation-stage evidence | The contents of the report |
| umber-finch-3.json | Final request succeeded according to the local record | Which exact fields the report contained |
| fcache | Most recently cached feature-switch state | Historical enablement over all past sessions |
| Glistening Summit .next / .last | Local start/planning or report-preparation timestamps | Server acceptance of a report |

The verdict is deliberately evidence-based. Missing local data is not treated as proof of non-execution.

## 6. Code map for reviewers

- default_paths() — operating-system path discovery.
- read_record() and timestamps() — safe, limited JSON-record inspection.
- switch_state() — reads the cached feature-flag state.
- contains() — read-only marker search in app.asar.
- scan_logs() — scans normal and gzip-compressed logs.
- scan_storage(), table_entries(), log_entries() — LevelDB parsing.
- summit_time() and report_summit() — timestamp-only Glistening Summit reporting.
- verdict() — maps collected evidence to the final result.
- is_loopback_host() / is_loopback_origin() — local-dashboard request restrictions.
- execute_scan() — fixed, shell-free subprocess invocation.

## 7. Review conclusion

The current repository is a **local evidence scanner, not an authentication client or identity service**. It reads local diagnostic artefacts and reports their timestamps/status. No Claude credentials, passwords, session cookies, API keys or bearer tokens are required for its operation.
