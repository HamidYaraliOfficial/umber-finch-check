---
title: Umber Finch Check
emoji: 🛡️
colorFrom: blue
colorTo: purple
sdk: static
app_file: index.html
fullWidth: true
pinned: true
license: apache-2.0
short_description: Local-first, read-only Claude Desktop privacy diagnostic
tags:
  - cybersecurity
  - privacy
  - diagnostics
  - open-source
  - python
  - claude-desktop
  - local-first
---

# Umber Finch Check

**An offline, read-only local diagnostic for known Umber Finch and Glistening Summit traces in Claude Desktop.**

> **Hosted demo boundary:** This Space is a showcase with synthetic sample output. It does not scan this host or a visitor's computer. For an actual check, download and run the tool locally.

- **Source code:** https://github.com/HamidYaraliOfficial/umber-finch-check
- **Releases:** https://github.com/HamidYaraliOfficial/umber-finch-check/releases
- **Authentication analysis:** https://github.com/HamidYaraliOfficial/umber-finch-check/blob/main/docs/AUTHENTICATION.md
- **Security notes:** https://github.com/HamidYaraliOfficial/umber-finch-check/blob/main/docs/SECURITY.md
- **فارسی:** https://github.com/HamidYaraliOfficial/umber-finch-check/blob/main/docs/README.fa.md
- **简体中文:** https://github.com/HamidYaraliOfficial/umber-finch-check/blob/main/docs/README.zh-CN.md

![Dashboard preview](images/dashboard-preview.svg)

*Illustrative design preview, not a scan of a real device.*

## What it checks

- The three known Umber Finch JSON records and their timestamps.
- Matching module-start and version indicators in normal and gzip-compressed Claude Desktop logs.
- A fixed marker in the local app archive (app.asar), where accessible.
- The most recently cached value of feature switch 4002574122.
- The latest readable timestamps for the separate Glistening Summit Local Storage/LevelDB keys.

## Evidence interpretation

| State | Meaning |
|---|---|
| IT STARTED | Local evidence indicates the app reached the permission/request stage. |
| IT WAS ACTIVATED | Local evidence indicates module activation. |
| IT RAN | The local final record indicates the report request succeeded. |
| NO TRACE FOUND | No matching trace was found in the accessible files; this does not prove that the check never ran. |
| UNCLEAR / COULD NOT CHECK | Evidence is missing, unreadable, or insufficient. |

## Run locally

Requirements: Python 3.9 or newer. The scanner uses the Python standard library.

**Windows:** double-click `run_windows.bat`, or run `py -3 umber_finch_check.py`.

**Linux:** run `chmod +x run_unix.sh && ./run_unix.sh`.

**macOS:** run `chmod +x run_macos.command && ./run_macos.command`.

The local browser dashboard is available through `run_web_windows.bat`, `run_web.sh`, or `run_macos_web.command` respectively.

## Privacy and authentication

This is a local diagnostic utility, not an authentication client. It has no application login, password database, OAuth/OIDC flow, API-key exchange, access-token issuance, refresh-token endpoint, or bearer-token validation.

The scanner does not make outbound HTTP requests or upload local records. The browser dashboard binds to `127.0.0.1`; its Host/Origin checks are local-request restrictions, not user authentication.

Never publish raw Claude profile folders, `umber-finch*.json`, `fcache`, raw LevelDB files, cookies, session files, passwords, API keys, or access tokens.

## Architecture

![Architecture](images/architecture.svg)

![Workflow](images/scan-workflow.svg)

## Limitations

The tool cannot reconstruct the contents of a report sent to a remote service. Missing files or rotated logs do not prove that the check never ran. Detailed trace interpretation is research-derived and may vary by app version and operating system.

## Credits

**Extended edition author and maintainer:** Hamid Yarali  
**Original diagnostic implementation attribution:** Rokas

This is an independent community project and is not affiliated with Anthropic. Licensed under Apache-2.0.
