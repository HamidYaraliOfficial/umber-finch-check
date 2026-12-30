# Umber Finch Check

**An offline, read-only diagnostic for local Umber Finch and Glistening Summit traces in Claude Desktop.**

[English](README.md) · [فارسی](docs/README.fa.md) · [简体中文](docs/README.zh-CN.md)

![Dashboard preview](docs/images/dashboard-preview.svg)

> **Extended edition created and maintained by Hamid Yarali.** This edition adds the local dashboard, multilingual documentation, cross-platform launchers, security notes and automated tests. It preserves attribution to the original diagnostic work and the researchers listed in [Credits and provenance](docs/SOURCES.md).

[![Tests](https://github.com/HamidYaraliOfficial/umber-finch-check/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/HamidYaraliOfficial/umber-finch-check/actions/workflows/tests.yml)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)

---

## 1. What this project does

Umber Finch Check examines **local Claude Desktop application files, saved records, logs and local-storage traces** for evidence associated with two reported device-check mechanisms:

- **Umber Finch** — the primary diagnostic. It looks for three local JSON records, the module-start log line, version references in application logs, and the cached value of a remote feature switch.
- **Glistening Summit** — a separate indicator associated with Claude's web code. It reads two keys from the Local Storage/leveldb directory and displays their timestamps separately. This result never changes the Umber Finch verdict.

The program is intended to help a device owner understand what the evidence on that computer supports. It does **not** determine the contents of any report, prove that a report contained particular data, or establish that a missing trace means the check never ran.

### What the result means

| Result | Evidence | Interpretation |
|---|---|---|
| **IT STARTED** | umber-finch.json or a matching start/request log line | The app reached the step that asked the service for permission. This alone does not mean the module executed. |
| **IT WAS ACTIVATED** | umber-finch-2.json or [umber-finch] worker forked | Evidence indicates the module was unlocked/activated. It does not by itself prove a report was accepted. |
| **IT RAN** | umber-finch-3.json | The local record indicates that the final report request succeeded. |
| **NO TRACE FOUND** | No positive local indicators | The available files contain no matching trace. Log rotation, deleted files, incomplete folders or platform differences can hide evidence. |
| **UNCLEAR / COULD NOT CHECK** | An unreadable record, inaccessible directory or missing data | There is not enough reliable local evidence for a conclusion. |

A zero exit code means that a positive trace was found; exit code 1 means no trace was found; exit code 2 means the inspection was inconclusive. An exit code is not a severity score.

## 2. Authentication analysis: there is no authentication subsystem

This repository is a **local diagnostic utility**, not a client/server account product. In the current codebase there is no application login flow, no user database, no password verification, no OAuth/OIDC integration, no API-key exchange, no access-token issuance, no refresh-token endpoint, and no bearer-token validation.

That distinction matters because a few local values can look like authentication material when viewed without context:

- **fcache / feature switch 4002574122:** this stores the most recently cached value of a Claude feature switch. It is application configuration state, **not an access token**.
- **cai_glistening_summit.next and .last:** these LevelDB entries can include an account identifier in their value. The scanner extracts and prints recognized timestamps, not the account identifier.
- **Umber Finch JSON records:** these may contain internal values or identifiers. The scanner removes the __internal__ field and reports selected status/time information rather than dumping record contents.

The local dashboard intentionally has no login page. It binds to 127.0.0.1, accepts only loopback Host and same-origin local requests, and exposes one fixed scan action. This is **local-request restriction, not user authentication**: it does not identify a Windows/macOS/Linux account and it is not intended to protect a machine from a malicious process already running as the same user.

The scanner performs no outbound HTTP request and does not send local files to Anthropic, GitHub, Hamid Yarali, or any other service. See [Authentication and request-flow analysis](docs/AUTHENTICATION.md) and [Security notes](docs/SECURITY.md).

## 3. Run the command-line scanner

### Requirements

- Python **3.9 or newer**.
- No third-party Python packages. The scanner and dashboard use the Python standard library.
- Claude Desktop is not required to be running while the scan is performed.

### Windows

Double-click run_windows.bat, or open Command Prompt in the repository directory:

~~~bat
run_windows.bat
~~~

Direct invocation is also supported:

~~~bat
py -3 umber_finch_check.py
~~~

### Linux

~~~bash
chmod +x run_unix.sh
./run_unix.sh
~~~

Or run python3 umber_finch_check.py directly.

### macOS

The same Unix launcher works on macOS:

~~~bash
chmod +x run_unix.sh
./run_unix.sh
~~~

You can also double-click run_macos.command on macOS. The scanner checks the standard Claude Desktop locations known to this implementation; it does not inspect Claude Code's ~/.claude directory.

### Optional custom paths

The existing scanner accepts repeated path arguments, which are useful for a non-standard installation or a test profile:

~~~bash
python3 umber_finch_check.py --data-dir "/path/to/Claude" --log-dir "/path/to/Claude/logs"
python3 umber_finch_check.py --app "/path/to/app.asar"
~~~

These are local filesystem paths. They are never uploaded.

## 4. Launch the graphical interface

The local web interface gives the same scanner a visual front end. It supports English, Persian and Simplified Chinese, and adapts to narrow screens.

**Windows:**

~~~bat
run_web_windows.bat
~~~

**Linux and macOS:**

~~~bash
chmod +x run_web.sh
./run_web.sh
~~~

On macOS, you can also double-click run_macos_web.command. The launcher opens the browser at:

~~~text
http://127.0.0.1:8765/
~~~

To start without opening a browser automatically:

~~~bash
python3 web_app.py --no-browser
~~~

To use another local port:

~~~bash
python3 web_app.py --port 8787
~~~

The service deliberately refuses non-loopback bind addresses. Do not reverse-proxy it, expose it through a public tunnel, or change the bind address to 0.0.0.0.

### Dashboard preview

![Umber Finch Check local dashboard preview](docs/images/dashboard-preview.svg)

The image is a **design preview**, not a scan result from a real device. The dashboard renders the actual command-line report after the user presses **Run scan**.

## 5. What the scanner inspects

The scanner derives standard paths from the current operating system and checks only local data:

| Platform | Main data location | Main log location |
|---|---|---|
| macOS | ~/Library/Application Support/Claude | ~/Library/Logs/Claude |
| Windows | LOCALAPPDATA, APPDATA, Store package profiles and moved-profile locations | Matching Claude profile logs directories |
| Linux | XDG_CONFIG_HOME/Claude, or ~/.config/Claude | logs directory under the data folder |

On Windows, the implementation also reads the current user's package registry entries to discover Microsoft Store install paths. It does not change registry values. Access to protected WindowsApps files may still be restricted by Windows.

### Primary Umber Finch artefacts

| Artefact | Meaning used by the scanner |
|---|---|
| umber-finch.json | Written before the first request to the service when the account-level check is enabled; interpreted as STARTED. |
| [umber-finch] worker forked | A log message associated with starting the module; interpreted as activation evidence. |
| umber-finch-2.json | A later local attestation-stage record; interpreted as activation evidence. |
| umber-finch-3.json | A record saved after the final request succeeds; interpreted as IT RAN. |
| fcache | The latest locally saved state of feature switch 4002574122; informational only and not a historical record of every switch change. |

The scanner also searches rotated and gzip-compressed logs for known version strings, update-only entries, the Umber Finch log marker, and other helper-start lines. Other helpers matter because their presence can indicate that logging was active during a period when no Umber Finch start line appears.

### Glistening Summit artefacts

The program reads the newest values of cai_glistening_summit.next and cai_glistening_summit.last from Claude Desktop's local LevelDB storage:

- **.next** is used as evidence that the separate check started or scheduled another run.
- **.last** is used as evidence that a report was prepared after a single sign-on login.

Neither key proves that a server accepted a report. The output intentionally omits the account identifier that may be present in a value.

## 6. Affected-version references and limits

The version families listed in the original research notes are:

- 19.28495.x
- 19.39161.0 through 19.39161.7
- 19.56994.x
- 20.3155.0 and 20.3155.1
- 20.5529.0 has also been reported by a repository issue as affected.

The original README states that the module was removed in 19.39161.8 and 20.3155.2; it also warns that version ordering alone is not proof of removal because 20.5529.0 was separately reported. Treat this list as a research-derived lookup, not a vendor guarantee. A version match means only that a version string appeared in local logs; it does not prove that the module ran.

Important limitations:

1. The scanner cannot recover deleted files, rotated-away logs, or historical feature-switch values that Claude overwrote.
2. Missing records do not prove that no report was sent.
3. The detailed trace semantics were primarily reverse-engineered from selected macOS builds. Other-platform output should be interpreted with the platform caveat shown by the program.
4. It does not inspect the contents of a report or reconstruct data sent to a service.
5. It does not scan Claude Code terminal state in ~/.claude, the claude.ai website in a browser profile, or unrelated anti-fraud scripts such as Sift.
6. It is not affiliated with Anthropic and should not be treated as an official vendor diagnostic.

## 7. Project architecture

~~~mermaid
flowchart TD
    A[User starts CLI or local dashboard] --> B[Platform path discovery]
    B --> C[Read local app archive and records]
    C --> D[Inspect logs and version traces]
    D --> E[Inspect Glistening Summit LevelDB keys]
    E --> F[Evidence-based verdict]
    F --> G[CLI report or local browser UI]
~~~

The dashboard uses this request flow:

~~~text
Browser
  | GET / and POST /api/scan
  v
web_app.py on 127.0.0.1
  | validate loopback Host / Origin
  | accept an empty JSON object only
  | launch a fixed Python command, shell=False
  v
umber_finch_check.py
  | read local Claude Desktop paths
  v
JSON response -> dashboard displays output as text
~~~

The server does not accept a path, shell command, arbitrary executable, token, or credentials from the browser.

## 8. Multi-language launchers

Python is the **single source of truth** for forensic parsing and verdict logic. Optional launchers are available for other runtimes:

| Launcher | Purpose | Requirements |
|---|---|---|
| launchers/node/umber-finch-check.mjs | Starts the Python scanner and forwards arguments and exit status | Node.js 18+ and Python 3.9+ |
| launchers/php/umber_finch_check.php | Starts the Python scanner using PHP proc_open() with an argument array | PHP 8+ and Python 3.9+ |
| launchers/rust/ | Small Rust executable that invokes Python without a shell | Rust toolchain and Python 3.9+ |

These are **launchers, not separate scanner implementations**. They do not reimplement LevelDB, gzip, record parsing or verdict rules in three languages. This avoids inconsistent results and duplicated security-sensitive parsing code.

Examples:

~~~bash
node launchers/node/umber-finch-check.mjs
php launchers/php/umber_finch_check.php
~~~

Build and run the Rust launcher from its directory:

~~~bash
cd launchers/rust
cargo run --release
~~~

## 9. Tests and continuous integration

Run all tests:

~~~bash
python -m unittest discover -s tests -v
python -m unittest -v test_umber_finch_check
~~~

The first command runs the dashboard security tests. The second runs the existing scanner regression suite. The GitHub Actions workflow runs Python 3.9–3.13 across Ubuntu, macOS and Windows.

The tests use temporary directories and synthetic records. Do not substitute personal Claude data into test fixtures.

## 10. Privacy and responsible issue reports

The program can display local paths and limited log excerpts. Before sharing output publicly:

- Remove your operating-system username and any private directory names.
- Never attach umber-finch*.json, fcache, the Local Storage directory, a raw LevelDB file, or an entire Claude profile.
- Do not share browser cookies, session files, authentication headers, API keys or access tokens.
- Share only the minimum redacted text needed to reproduce a bug.

For more detail, read [Security notes](docs/SECURITY.md) and [Authentication and request flow](docs/AUTHENTICATION.md).

## 11. Research sources and credits

The original research trail includes [LiteLoaderCC's report](https://github.com/LiteLoaderCC/claude-risk-control-report), [B1anYu's telemetry audit](https://github.com/B1anYu/claude-telemetry-audit), [SteamDB's installer notes](https://steamdb.com/en/ai/claude-desktop-umber-finch-device-check), [ZeroTB's analysis](https://www.zerotb.ai/blogs/claude-desktop-umber-finch-device-check-soc-2/), [XenoSpectrum](https://xenospectrum.com/en/claude-desktop-device-check-test/), [AI Game Dev](https://ai-game.dev/blog/claude-desktop-device-fingerprinting-game-developers), [Kingy AI](https://kingy.ai/blog/claude-desktop-umber-finch-mac/), and [Sulat's Linux investigation](https://news.sulat.com/2026/12/28/claude-desktop-device-check/). See [SOURCES.md](docs/SOURCES.md) for the recorded build hashes and attribution.

Anthropic's explanation and removal notice is available in its [support article](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude). The upstream project also credited community members who tested Windows/Linux paths and fixed version parsing. Those contributions remain acknowledged in the research notes.

## 12. Author, affiliation and license

**Extended edition author and maintainer:** Hamid Yarali  
GitHub: [@HamidYaraliOfficial](https://github.com/HamidYaraliOfficial)

The original diagnostic implementation and initial write-up were credited to Rokas in the source README. The extended edition retains that attribution and the broader research credits. It is an independent community utility and is **not affiliated with Anthropic**.

Licensed under the [Apache License 2.0](LICENSE).
