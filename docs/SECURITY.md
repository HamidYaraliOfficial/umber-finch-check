# Security and Privacy Notes

## Security model

Umber Finch Check is designed as a local, read-only diagnostic. The intended user is the owner/operator of the computer being inspected. The tool does not require administrator privileges for normal operation, does not upload data and does not change Claude Desktop settings.

## Data it may read

Depending on the operating system and installation, the scanner may read:

- Claude Desktop application archive files (app.asar) to search for a fixed module marker;
- the application's JSON records and its fcache feature-state file;
- plain and gzip-compressed application logs;
- files in Local Storage/leveldb needed to recover two Glistening Summit timestamps;
- on Windows, current-user package registry entries used to discover Store installation paths.

The project does not intentionally modify, delete, rename or transmit these files.

## Data it reports

The command-line report may include shortened local paths, application versions, timestamps, status labels and a limited number of matching log messages. The scanner avoids printing raw JSON record contents and avoids printing the account identifier embedded in the Glistening Summit values.

Even limited diagnostic output can reveal a username, installation path, app version or usage timing. Review and redact output before posting it publicly.

## Local dashboard

- Binds to 127.0.0.1 by default.
- Rejects non-loopback Host values and non-local browser Origin values.
- Serves only the bundled dashboard and a small health endpoint.
- Exposes a single fixed POST /api/scan action.
- Accepts an empty JSON object only; it cannot receive a path or a shell command.
- Uses an execution lock and a 120-second subprocess timeout.
- Invokes Python with an argument array and shell=False.
- Sets Cache-Control: no-store, X-Content-Type-Options: nosniff, a restrictive Content Security Policy and Referrer-Policy: no-referrer.
- Uses textContent to display scanner output in the browser.

This is not a user-authentication mechanism. Any process able to connect to the local loopback port as the local user may be able to interact with the dashboard. Keep the service running only while needed and stop it with Ctrl+C.

## Safe reporting

Do not attach any of the following to a public issue:

- umber-finch.json, umber-finch-2.json, umber-finch-3.json;
- fcache;
- any raw LevelDB .ldb, .sst or .log file;
- the full Local Storage folder or the entire Claude profile;
- browser cookies, session files, authentication headers, passwords or API tokens.

If an issue needs a scanner report, redact operating-system usernames, private directory names and any log excerpt that may contain account details. Share the minimum relevant lines only.

## Scope and limitations

This utility is not an antivirus product, a forensic disk imager, a packet monitor or an official Anthropic diagnostic. It cannot prove the contents of a report, reconstruct data sent to a server, recover overwritten feature switches, or guarantee that no activity occurred when local traces are absent.

The scanner's detailed record interpretation is grounded in the upstream research and selected application builds. Differences in other platforms or versions may affect what is visible.

## Security issue reports

Please do not publish secrets or unredacted personal records in an issue. Report the affected operating system, Python version, safe reproduction steps and a redacted error message.
