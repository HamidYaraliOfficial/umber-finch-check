# Umber Finch Check

[English](#english) · [فارسی](#فارسی) · [简体中文](#简体中文)

![Umber Finch Check dashboard](docs/images/dashboard-preview.svg)

[Repository](https://github.com/HamidYaraliOfficial/umber-finch-check) · [Releases](https://github.com/HamidYaraliOfficial/umber-finch-check/releases) · [Packages](https://github.com/users/HamidYaraliOfficial/packages?repo_name=umber-finch-check) · [Actions](https://github.com/HamidYaraliOfficial/umber-finch-check/actions)

---

## English

**An offline, read-only diagnostic for local Umber Finch and Glistening Summit traces in Claude Desktop.**

[English](#english) · [فارسی](#فارسی) · [简体中文](#简体中文)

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

### Architecture and scan workflow

These diagrams are based on the current source code. The Python scanner is the single diagnostic engine; Node.js, PHP and Rust are optional launch adapters. The Glistening Summit timestamp summary is reported separately from the primary Umber Finch verdict.

![Umber Finch Check system architecture](docs/images/architecture.svg)

![Umber Finch Check scanning workflow](docs/images/scan-workflow.svg)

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

Install the command-line package directly from this repository:

~~~bash
python -m pip install git+https://github.com/HamidYaraliOfficial/umber-finch-check.git
umber-finch-check --help
~~~

The package installation exposes the CLI scanner. The graphical dashboard remains available from a cloned/downloaded source tree so its static web assets stay alongside web_app.py.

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



## Releases, downloads and container package

- **GitHub Releases:** [open the release page](https://github.com/HamidYaraliOfficial/umber-finch-check/releases). The release workflow builds a ZIP source bundle, a TAR.GZ source bundle and a SHA-256 checksum file. The first stable release is tagged v1.0.0 after the full cross-platform Tests workflow succeeds for the release-marked main commit.
- **GitHub Packages:** [open the package list](https://github.com/users/HamidYaraliOfficial/packages?repo_name=umber-finch-check). The supported GitHub Packages format for this tool is an OCI/Docker image published to GitHub Container Registry (GHCR). GitHub Packages does not provide a PyPI-compatible Python registry.
- **Container image:** ghcr.io/hamidyaraliofficial/umber-finch-check:main. The image is a convenience option for Linux/macOS users who can mount Claude Desktop data and log directories into a container. Native BAT/Shell launchers remain the recommended cross-platform path.

Pull the image after the package workflow has completed:

~~~bash
docker pull ghcr.io/hamidyaraliofficial/umber-finch-check:main
~~~

Example for a Linux Claude Desktop profile:

~~~bash
docker run --rm --network none --read-only --cap-drop=ALL --security-opt=no-new-privileges \
  --mount type=bind,source="$HOME/.config/Claude",target=/scan/data,readonly \
  --mount type=bind,source="$HOME/.config/Claude/logs",target=/scan/logs,readonly \
  ghcr.io/hamidyaraliofficial/umber-finch-check:main \
  --data-dir /scan/data --log-dir /scan/logs
~~~

Example for macOS:

~~~bash
docker run --rm --network none --read-only --cap-drop=ALL --security-opt=no-new-privileges \
  --mount type=bind,source="$HOME/Library/Application Support/Claude",target=/scan/data,readonly \
  --mount type=bind,source="$HOME/Library/Logs/Claude",target=/scan/logs,readonly \
  ghcr.io/hamidyaraliofficial/umber-finch-check:main \
  --data-dir /scan/data --log-dir /scan/logs
~~~

The container examples inspect only the profile data and log directories that are mounted. The host-installed `app.asar` is not visible inside the container unless you mount it separately and pass `--app /scan/app.asar`; the native launchers perform normal host-path discovery.

The container cannot inspect the Windows package registry or Windows Store installation metadata. On Windows, use run_windows.bat or run_web_windows.bat. A first GHCR publication is private by default; the package owner must change its visibility to Public in Package settings before anonymous pulls are available. See [Release and package publishing](docs/RELEASES_AND_PACKAGES.md).

## Contributors, authorship and language statistics

**Extended edition author and maintainer:** [Hamid Yarali](https://github.com/HamidYaraliOfficial).

The repository currently has one GitHub contributor because the commits in this repository's visible history are attributed to Hamid Yarali. The initial upstream diagnostic implementation and first write-up were credited to Rokas; community testing and research credits are recorded in [SOURCES.md](docs/SOURCES.md). Acknowledgements are not fabricated as GitHub commits, so the Contributors graph reflects actual commit attribution.

GitHub calculates the Languages panel automatically from tracked source files. The project includes Python scanner code, HTML/CSS/JavaScript dashboard assets, and optional Node.js, PHP and Rust launch adapters. The launch adapters delegate to Python; they are not independent implementations of the diagnostic engine.


---

## فارسی

**ابزار تشخیصی آفلاین و فقط‌خواندنی برای جست‌وجوی ردپاهای محلی Umber Finch و Glistening Summit در Claude Desktop**

[English](#english) · [فارسی](#فارسی) · [简体中文](#简体中文)

![پیش‌نمایش داشبورد](docs/images/dashboard-preview.svg)

> **نویسنده و نگه‌دارنده نسخه توسعه‌یافته: حمید یارعلی (Hamid Yarali)**  
> این نسخه دارای رابط گرافیکی محلی، مستندات سه‌زبانه، راه‌اندازهای سیستم‌عامل‌های مختلف، توضیحات امنیتی و آزمون‌های تکمیلی است. انتساب نسخه اولیه و پژوهشگران اصلی حفظ شده است؛ جزئیات در [منابع و قدردانی‌ها](docs/SOURCES.md) آمده است.

---

## ۱. این پروژه چه کاری انجام می‌دهد؟

Umber Finch Check فایل‌های محلی برنامه Claude Desktop، رکوردهای ذخیره‌شده، گزارش‌های اجرایی و داده‌های Local Storage را بررسی می‌کند تا نشانه‌های مرتبط با دو سازوکار گزارش‌شده را پیدا کند:

- **Umber Finch:** بررسی اصلی پروژه. سه فایل JSON، پیام شروع ماژول در گزارش‌ها، نسخه‌های برنامه و آخرین مقدار ذخیره‌شده یک Feature Flag بررسی می‌شوند.
- **Glistening Summit:** نشانگری جداگانه که به کد وب Claude نسبت داده شده است. ابزار دو کلید را از پوشه Local Storage/leveldb می‌خواند و فقط زمان‌های قابل‌تشخیص را نشان می‌دهد. نتیجه این بخش هیچ تغییری در نتیجه Umber Finch ایجاد نمی‌کند.

هدف ابزار این است که به مالک دستگاه کمک کند بفهمد شواهد باقی‌مانده روی همان دستگاه چه چیزی را پشتیبانی می‌کنند. این ابزار محتوای گزارش ارسالی را بازیابی نمی‌کند، ثابت نمی‌کند چه داده‌هایی ارسال شده‌اند و نبودن یک فایل را به معنای عدم اجرای قطعی بررسی تلقی نمی‌کند.

### معماری سامانه و جریان اسکن

نمودارهای زیر معماری واقعی کد را نشان می‌دهند: موتور اصلی اسکن در Python اجرا می‌شود، راه‌اندازهای Node.js، PHP و Rust فقط آن را فراخوانی می‌کنند و گزارش Glistening Summit جدا از نتیجهٔ اصلی Umber Finch ارائه می‌شود.

نمودارهای معماری و جریان اسکن در بخش انگلیسی همین README قابل مشاهده‌اند: [معماری سامانه](docs/images/architecture.svg) · [جریان اسکن](docs/images/scan-workflow.svg).

## ۲. نتیجه‌ها چگونه تفسیر می‌شوند؟

| نتیجه | شاهد محلی | تفسیر |
|---|---|---|
| **IT STARTED** | فایل umber-finch.json یا پیام شروع/درخواست متناظر | برنامه به مرحله درخواست مجوز از سرویس رسیده است؛ این موضوع به‌تنهایی به معنای اجرای ماژول نیست. |
| **IT WAS ACTIVATED** | فایل umber-finch-2.json یا پیام [umber-finch] worker forked | شواهد نشان می‌دهد ماژول فعال یا از حالت قفل خارج شده است؛ پذیرش گزارش نهایی را اثبات نمی‌کند. |
| **IT RAN** | فایل umber-finch-3.json | رکورد محلی نشان می‌دهد درخواست نهایی گزارش موفق شده است. |
| **NO TRACE FOUND** | هیچ نشانه مثبت محلی پیدا نشده است | در فایل‌های قابل‌دسترسی ردپای متناظری پیدا نشده؛ چرخش گزارش‌ها، حذف فایل‌ها و ناقص‌بودن مسیرها می‌توانند شواهد را از بین ببرند. |
| **UNCLEAR / COULD NOT CHECK** | رکورد خراب، مسیر غیرقابل‌خواندن یا داده ناکافی | شواهد معتبر کافی برای نتیجه‌گیری وجود ندارد. |

کد خروجی صفر یعنی شاهد مثبت پیدا شده، کد ۱ یعنی ردپایی پیدا نشده و کد ۲ یعنی بررسی قطعی نبوده است. کد خروجی شاخص شدت یا میزان خطر نیست.

## ۳. تحلیل احراز هویت: این مخزن سامانه ورود ندارد

این مخزن یک **ابزار تشخیصی محلی** است، نه یک سرویس حساب کاربری یا کلاینت احراز هویت. در کد فعلی هیچ فرم ورود، پایگاه داده کاربران، بررسی گذرواژه، اتصال OAuth/OIDC، تبادل API Key، صدور Access Token، Refresh Token یا اعتبارسنجی Bearer Token وجود ندارد.

چند مقدار محلی ممکن است در نگاه اول با اطلاعات احراز هویت اشتباه گرفته شوند:

- **fcache و شناسه Feature Switch برابر 4002574122:** آخرین وضعیت ذخیره‌شده یک قابلیت Claude را نگه می‌دارد. این مقدار تنظیمات محلی برنامه است، نه Access Token.
- **کلیدهای cai_glistening_summit.next و cai_glistening_summit.last:** مقدار این ورودی‌های LevelDB ممکن است شناسه حساب داشته باشد. اسکنر زمان قابل‌تشخیص را استخراج می‌کند و شناسه حساب را چاپ نمی‌کند.
- **رکوردهای JSON مربوط به Umber Finch:** ممکن است حاوی مقادیر داخلی یا شناسه باشند. تابع خواندن رکورد، عضو __internal__ را کنار می‌گذارد و به‌جای چاپ کامل داده‌ها فقط وضعیت و زمان‌های منتخب را گزارش می‌کند.

رابط گرافیکی عمداً صفحه ورود ندارد. سرور محلی روی 127.0.0.1 اجرا می‌شود، درخواست‌های Host و Origin را به اتصال محلی محدود می‌کند و فقط یک عملیات ثابت اسکن را ارائه می‌دهد. این محدودسازی **احراز هویت کاربر نیست**؛ سرور هویت حساب ویندوز، macOS یا Linux را تشخیص نمی‌دهد و در برابر بدافزاری که از قبل با دسترسی همان کاربر اجرا شده، مرز امنیتی محسوب نمی‌شود.

اسکنر هیچ درخواست خروجی HTTP ایجاد نمی‌کند و فایل‌های محلی را به Anthropic، GitHub، حمید یارعلی یا سرویس دیگری ارسال نمی‌کند. برای جزئیات فنی، [تحلیل احراز هویت و جریان درخواست](docs/AUTHENTICATION.md) و [یادداشت‌های امنیتی](docs/SECURITY.md) را بخوانید.

## ۴. پیش‌نیازها

- Python نسخه **3.9 یا بالاتر**.
- هیچ کتابخانه شخص ثالث Python لازم نیست؛ اسکنر و داشبورد از کتابخانه استاندارد Python استفاده می‌کنند.
- لازم نیست Claude Desktop هنگام اجرای اسکن باز باشد.
- اجرای معمول ابزار به دسترسی Administrator یا Root نیاز ندارد.

## ۵. اجرای ابزار خط فرمان

### Windows

فایل run_windows.bat را اجرا کنید یا در Command Prompt از پوشه پروژه دستور زیر را بزنید:

~~~bat
run_windows.bat
~~~

اجرای مستقیم:

~~~bat
py -3 umber_finch_check.py
~~~

### Linux

~~~bash
chmod +x run_unix.sh
./run_unix.sh
~~~

یا:

~~~bash
python3 umber_finch_check.py
~~~

### macOS

همان راه‌انداز Unix برای macOS نیز قابل استفاده است:

~~~bash
chmod +x run_unix.sh
./run_unix.sh
~~~

یا مستقیماً Python را اجرا کنید. در macOS می‌توانید فایل run_macos.command را نیز دوبار کلیک کنید. ابزار پوشه Claude Code یعنی ~/.claude را بررسی نمی‌کند؛ محدوده آن Claude Desktop است.

### مسیرهای سفارشی

برای نصب‌های غیرمعمول یا پروفایل آزمایشی می‌توان مسیرها را به‌صورت دستی تعیین کرد:

~~~bash
python3 umber_finch_check.py --data-dir "/path/to/Claude" --log-dir "/path/to/Claude/logs"
python3 umber_finch_check.py --app "/path/to/app.asar"
~~~

این مسیرها فقط روی سیستم خودتان خوانده می‌شوند و آپلود نمی‌شوند.

## ۶. اجرای رابط گرافیکی

رابط وب محلی همان اسکنر را با یک داشبورد گرافیکی ارائه می‌کند. زبان‌های انگلیسی، فارسی و چینی ساده را پشتیبانی می‌کند و برای صفحه‌نمایش کوچک نیز واکنش‌گرا است.

**ویندوز:**

~~~bat
run_web_windows.bat
~~~

**لینوکس و مک:**

~~~bash
chmod +x run_web.sh
./run_web.sh
~~~

در macOS امکان اجرای رابط با دوبار کلیک روی run_macos_web.command نیز وجود دارد. مرورگر به نشانی زیر باز می‌شود:

~~~text
http://127.0.0.1:8765/
~~~

برای اجرا بدون بازشدن خودکار مرورگر:

~~~bash
python3 web_app.py --no-browser
~~~

برای انتخاب پورت محلی دیگر:

~~~bash
python3 web_app.py --port 8787
~~~

سرور فقط به آدرس Loopback اجازه Bind می‌دهد. آن را پشت Reverse Proxy قرار ندهید، در معرض اینترنت نگذارید و آدرس Bind را به 0.0.0.0 تغییر ندهید.

### پیش‌نمایش رابط کاربری

![پیش‌نمایش رابط محلی Umber Finch Check](docs/images/dashboard-preview.svg)

این تصویر **پیش‌نمایش طراحی رابط** است، نه خروجی اسکن یک دستگاه واقعی. پس از فشردن دکمه اجرای اسکن، گزارش واقعی خط فرمان در داشبورد نمایش داده می‌شود.

## ۷. اسکنر چه چیزهایی را بررسی می‌کند؟

اسکنر با توجه به سیستم‌عامل مسیرهای متعارف را پیدا می‌کند و فقط داده‌های محلی را می‌خواند:

| سیستم‌عامل | مسیر اصلی داده | مسیر اصلی گزارش‌ها |
|---|---|---|
| macOS | ~/Library/Application Support/Claude | ~/Library/Logs/Claude |
| Windows | مسیرهای LOCALAPPDATA و APPDATA، پروفایل‌های Microsoft Store و پوشه‌های انتقال پروفایل | پوشه logs پروفایل‌های Claude |
| Linux | مسیر XDG_CONFIG_HOME/Claude یا ~/.config/Claude | پوشه logs داخل مسیر داده |

در ویندوز، برنامه برای پیدا کردن محل نصب Microsoft Store ورودی‌های Registry مربوط به کاربر جاری را می‌خواند؛ هیچ مقداری در Registry تغییر نمی‌کند. ممکن است Windows دسترسی به بعضی فایل‌های WindowsApps را محدود کرده باشد.

### فایل‌های Umber Finch

| فایل یا نشانه | برداشت اسکنر |
|---|---|
| umber-finch.json | پیش از نخستین درخواست به سرویس، در صورت فعال بودن بررسی برای حساب؛ وضعیت STARTED |
| [umber-finch] worker forked | پیام ثبت‌شده هنگام شروع ماژول؛ شاهد فعال‌سازی |
| umber-finch-2.json | رکورد مرحله بعدی Attestation؛ شاهد فعال‌سازی |
| umber-finch-3.json | رکوردی که پس از موفقیت درخواست نهایی ذخیره شده؛ وضعیت IT RAN |
| fcache | آخرین وضعیت ذخیره‌شده Feature Switch شماره 4002574122؛ صرفاً اطلاعاتی و نه سابقه کامل تغییرات |

اسکنر گزارش‌های عادی و فشرده‌شده با gzip را نیز بررسی می‌کند. نسخه‌های شناخته‌شده، پیام‌های صرفاً مربوط به به‌روزرسانی، پیام Umber Finch و شروع Helperهای دیگر استخراج می‌شوند. وجود Helperهای دیگر می‌تواند نشان دهد ثبت گزارش در یک بازه زمانی فعال بوده است؛ بنابراین نبود پیام Umber Finch در آن بازه معنادارتر می‌شود.

### نشانه‌های Glistening Summit

دو مقدار جدیدتر کلیدهای cai_glistening_summit.next و cai_glistening_summit.last از LevelDB محلی خوانده می‌شوند:

- **next:** نشانه شروع بررسی جداگانه یا برنامه‌ریزی اجرای بعدی.
- **last:** نشانه آماده‌سازی گزارش پس از ورود Single Sign-On.

هیچ‌کدام پذیرش گزارش توسط سرور را اثبات نمی‌کنند. شناسه حساب احتمالی موجود در مقدار این رکوردها در خروجی چاپ نمی‌شود.

## ۸. نسخه‌های گزارش‌شده و محدودیت‌ها

خانواده نسخه‌هایی که در یادداشت پژوهشی نسخه اولیه آمده‌اند:

- 19.28495.x
- از 19.39161.0 تا 19.39161.7
- 19.56994.x
- نسخه‌های 20.3155.0 و 20.3155.1
- نسخه 20.5529.0 نیز در یکی از Issueهای مخزن به‌عنوان نسخه دارای مؤلفه گزارش شده است.

README اولیه حذف ماژول را در نسخه‌های 19.39161.8 و 20.3155.2 ذکر می‌کند؛ با این حال، چون درباره 20.5529.0 گزارش جداگانه‌ای وجود دارد، صرفاً بزرگ‌تر بودن شماره نسخه تضمین حذف مؤلفه نیست. این فهرست مرجع مبتنی بر پژوهش است، نه تضمین رسمی سازنده. پیدا شدن رشته نسخه در Log فقط نشان می‌دهد آن رشته ثبت شده است و اجرای ماژول را ثابت نمی‌کند.

محدودیت‌های مهم:

1. فایل حذف‌شده، Log چرخش‌یافته یا مقدار قبلی Feature Switch که بازنویسی شده باشد قابل بازیابی نیست.
2. نبود رکورد، اثبات نمی‌کند که گزارشی ارسال نشده است.
3. تفسیر دقیق رکوردها عمدتاً با مهندسی معکوس نسخه‌های منتخب macOS انجام شده است؛ نتایج سایر سیستم‌عامل‌ها باید با هشدار پلتفرم نمایش‌داده‌شده در برنامه خوانده شوند.
4. ابزار محتوای گزارش ارسالی را بررسی یا داده ارسالی به سرویس را بازسازی نمی‌کند.
5. وضعیت Claude Code در ~/.claude، نسخه وب claude.ai در پروفایل مرورگر و اسکریپت‌های ضدتقلب نامرتبط مانند Sift در محدوده اسکن نیستند.
6. این ابزار محصول رسمی Anthropic نیست و نباید به‌عنوان ابزار تشخیصی رسمی آن شرکت معرفی شود.

## ۹. معماری پروژه

~~~text
کاربر
  |
  +--> اجرای CLI یا بازکردن داشبورد محلی
          |
          v
   کشف مسیرهای مخصوص سیستم‌عامل
          |
          v
   خواندن آرشیو برنامه و رکوردهای محلی
          |
          v
   بررسی Logها و نسخه‌های برنامه
          |
          v
   خواندن کلیدهای LevelDB مربوط به Glistening Summit
          |
          v
   نتیجه‌گیری مبتنی بر شواهد
          |
          +--> خروجی ترمینال
          +--> نمایش در رابط وب محلی
~~~

جریان درخواست رابط وب:

~~~text
مرورگر
  | GET / و POST /api/scan
  v
web_app.py روی 127.0.0.1
  | بررسی Host و Origin محلی
  | پذیرش فقط یک JSON خالی
  | اجرای فرمان ثابت Python با shell=False
  v
umber_finch_check.py
  | خواندن مسیرهای محلی Claude Desktop
  v
پاسخ JSON و نمایش متن گزارش در داشبورد
~~~

سرور از مرورگر مسیر دلخواه، فرمان Shell، فایل آپلودی، توکن یا اعتبارنامه دریافت نمی‌کند.

## ۱۰. راه‌اندازهای چندزبانه

Python تنها **مرجع اصلی منطق اسکن و تحلیل شواهد** است. برای محیط‌های دیگر راه‌انداز اختیاری اضافه شده است:

| راه‌انداز | کاربرد | پیش‌نیاز |
|---|---|---|
| launchers/node/umber-finch-check.mjs | اجرای اسکنر Python و انتقال آرگومان‌ها و کد خروجی | Node.js 18+ و Python 3.9+ |
| launchers/php/umber_finch_check.php | اجرای اسکنر از طریق PHP proc_open و آرایه آرگومان | PHP 8+ و Python 3.9+ |
| launchers/rust/ | برنامه کوچک Rust برای اجرای Python بدون Shell | ابزارهای Rust و Python 3.9+ |

این فایل‌ها **راه‌انداز هستند، نه پیاده‌سازی مستقل اسکنر**. منطق LevelDB، gzip، تجزیه رکوردها و قواعد نتیجه‌گیری در چند زبان کپی نشده است؛ در نتیجه خروجی‌ها از یک منبع واحد به دست می‌آیند و خطر اختلاف نسخه‌ها کمتر می‌شود.

نمونه اجرا:

~~~bash
node launchers/node/umber-finch-check.mjs
php launchers/php/umber_finch_check.php
~~~

ساخت و اجرای راه‌انداز Rust:

~~~bash
cd launchers/rust
cargo run --release
~~~

## ۱۱. آزمون‌ها و CI

آزمون‌ها را اجرا کنید:

~~~bash
python -m unittest discover -s tests -v
python -m unittest -v test_umber_finch_check
~~~

دستور اول آزمون‌های امنیتی داشبورد و دستور دوم آزمون‌های رگرسیون اسکنر اصلی را اجرا می‌کند. گردش‌کار GitHub Actions نسخه‌های Python 3.9 تا 3.13 را روی Ubuntu، macOS و Windows آزمایش می‌کند.

آزمون‌ها از پوشه موقت و داده ساختگی استفاده می‌کنند؛ اطلاعات شخصی Claude را وارد Fixtureهای آزمون نکنید.

## ۱۲. حریم خصوصی و گزارش مشکل

خروجی برنامه ممکن است مسیر محلی، نسخه برنامه، زمان و چند خط محدود از Log را نشان دهد. پیش از انتشار عمومی خروجی:

- نام کاربر سیستم‌عامل و مسیرهای خصوصی را حذف کنید.
- فایل‌های umber-finch*.json، فایل fcache، پوشه Local Storage، فایل خام LevelDB یا کل پروفایل Claude را ضمیمه نکنید.
- Cookie مرورگر، فایل نشست، Header احراز هویت، API Key یا Access Token را منتشر نکنید.
- فقط حداقل متن لازم برای بازتولید خطا را به اشتراک بگذارید.

برای جزئیات بیشتر [یادداشت‌های امنیتی](docs/SECURITY.md) و [تحلیل احراز هویت](docs/AUTHENTICATION.md) را ببینید.

## ۱۳. نویسنده، اعتبار و مجوز

**نویسنده و نگه‌دارنده نسخه توسعه‌یافته:** حمید یارعلی (Hamid Yarali)  
GitHub: [HamidYaraliOfficial](https://github.com/HamidYaraliOfficial)

در README نسخه مبنا، پیاده‌سازی اولیه و نگارش اولیه به Rokas نسبت داده شده است. این نسخه توسعه‌یافته آن انتساب و اعتبار پژوهشگران و مشارکت‌کنندگان را حفظ می‌کند. پروژه مستقل است و به Anthropic وابستگی سازمانی ندارد.

مجوز: [Apache License 2.0](LICENSE). منابع پژوهشی و قدردانی‌ها در [SOURCES.md](docs/SOURCES.md) ثبت شده‌اند.



## انتشار نسخه، دانلود و بسته نرم‌افزاری

- **GitHub Releases:** [صفحه انتشار نسخه‌ها](https://github.com/HamidYaraliOfficial/umber-finch-check/releases). گردش‌کار انتشار یک فایل ZIP، یک فایل TAR.GZ و فایل checksum از نوع SHA-256 تولید می‌کند. نخستین نسخه پایدار با برچسب v1.0.0 منتشر می‌شود.
- **GitHub Packages:** [صفحه بسته‌ها](https://github.com/users/HamidYaraliOfficial/packages?repo_name=umber-finch-check). قالب مناسب این پروژه در GitHub Packages، تصویر OCI/Docker در GitHub Container Registry یا GHCR است. GitHub Packages رجیستری سازگار با PyPI برای Python ارائه نمی‌کند.
- **تصویر کانتینر:** ghcr.io/hamidyaraliofficial/umber-finch-check:main. این گزینه برای کاربران Linux/macOS است که بتوانند پوشه داده و Log برنامه Claude Desktop را به کانتینر Mount کنند. برای استفاده چندسیستمی همچنان راه‌اندازهای BAT و Shell گزینه اصلی هستند.

پس از پایان موفق گردش‌کار انتشار بسته:

~~~bash
docker pull ghcr.io/hamidyaraliofficial/umber-finch-check:main
~~~

نمونه اجرا در Linux:

~~~bash
docker run --rm --network none --read-only --cap-drop=ALL --security-opt=no-new-privileges \
  --mount type=bind,source="$HOME/.config/Claude",target=/scan/data,readonly \
  --mount type=bind,source="$HOME/.config/Claude/logs",target=/scan/logs,readonly \
  ghcr.io/hamidyaraliofficial/umber-finch-check:main \
  --data-dir /scan/data --log-dir /scan/logs
~~~

نمونه اجرا در macOS:

~~~bash
docker run --rm --network none --read-only --cap-drop=ALL --security-opt=no-new-privileges \
  --mount type=bind,source="$HOME/Library/Application Support/Claude",target=/scan/data,readonly \
  --mount type=bind,source="$HOME/Library/Logs/Claude",target=/scan/logs,readonly \
  ghcr.io/hamidyaraliofficial/umber-finch-check:main \
  --data-dir /scan/data --log-dir /scan/logs
~~~

این نمونه‌های کانتینر فقط پوشه‌های داده و گزارش‌هایی را بررسی می‌کنند که Mount شده‌اند. فایل `app.asar` سیستم میزبان داخل کانتینر قابل مشاهده نیست، مگر آنکه جداگانه با دسترسی فقط‌خواندنی Mount شود و آرگومان `--app /scan/app.asar` به اسکنر داده شود؛ راه‌اندازهای بومی مسیرهای میزبان را عادی کشف می‌کنند.

کانتینر امکان خواندن Registry ویندوز یا اطلاعات نصب Microsoft Store را ندارد؛ در Windows از run_windows.bat یا run_web_windows.bat استفاده کنید. بسته تازه‌منتشرشده GHCR به‌صورت پیش‌فرض Private است. برای Pull عمومی باید مالک بسته در بخش Package settings سطح دسترسی را به Public تغییر دهد. راهنمای کامل در [راهنمای انتشار Release و Package](docs/RELEASES_AND_PACKAGES.md) آمده است.

## مشارکت‌کنندگان، نویسندگان و زبان‌های برنامه‌نویسی

**نویسنده و نگه‌دارنده نسخه توسعه‌یافته:** [حمید یارعلی (Hamid Yarali)](https://github.com/HamidYaraliOfficial).

در حال حاضر GitHub یک مشارکت‌کننده نشان می‌دهد، زیرا Commitهای موجود در تاریخچه قابل‌مشاهده این مخزن به حمید یارعلی منتسب هستند. پیاده‌سازی تشخیصی اولیه و نگارش نخستین README در نسخه مبنا به Rokas نسبت داده شده و مشارکت‌های پژوهشی و آزمون جامعه در [SOURCES.md](docs/SOURCES.md) ثبت شده‌اند. برای افزایش صوری Contributorها Commit جعلی ایجاد نشده است.

GitHub بخش Languages را به‌صورت خودکار و بر اساس فایل‌های کد ردیابی‌شده محاسبه می‌کند. این پروژه شامل اسکنر Python، رابط HTML/CSS/JavaScript و راه‌اندازهای اختیاری Node.js، PHP و Rust است. راه‌اندازها منطق اسکن را در Python اجرا می‌کنند و موتورهای مستقل نیستند.


---

## 简体中文

**用于检查 Claude Desktop 中 Umber Finch 与 Glistening Summit 本地痕迹的离线、只读诊断工具。**

[English](#english) · [فارسی](#فارسی) · [简体中文](#简体中文)

![仪表板预览](docs/images/dashboard-preview.svg)

> **扩展版本作者与维护者：Hamid Yarali（哈米德·亚拉利）。**  
> 本版本增加了本地可视化界面、三语文档、跨平台启动脚本、安全说明和自动化测试，同时保留原始诊断工作及研究人员的署名。详见[来源与致谢](docs/SOURCES.md)。

---

## 1. 项目功能

Umber Finch Check 会检查 Claude Desktop 的本地应用文件、保存记录、运行日志和本地存储痕迹，以寻找与两种已报告设备检查机制有关的证据：

- **Umber Finch：**主要检查对象。工具检查三个本地 JSON 记录、模块启动日志、应用日志中的版本信息，以及远程功能开关在本地缓存中的最近状态。
- **Glistening Summit：**独立的辅助指示，与 Claude 网页代码中的一项检查有关。工具读取 Local Storage/leveldb 中的两个键，并单独显示可识别的时间戳。该结果不会改变 Umber Finch 的主要结论。

本项目旨在帮助设备所有者理解本机现存证据能够支持什么结论。它不会还原报告正文，不会证明报告包含了哪些具体数据，也不会把本地记录缺失当作该检查从未运行的证明。

### 系统架构与扫描流程

下方图示对应当前源代码：Python 是唯一的诊断引擎；Node.js、PHP 和 Rust 仅作为可选启动适配器；Glistening Summit 时间摘要与 Umber Finch 主判定分开显示。

系统架构与扫描流程图见上方英文说明：[系统架构](docs/images/architecture.svg) · [扫描流程](docs/images/scan-workflow.svg)。

## 2. 结果说明

| 结果 | 本地证据 | 含义 |
|---|---|---|
| **IT STARTED** | umber-finch.json 或匹配的启动/请求日志 | 应用到达向服务请求许可的阶段；这本身并不代表模块已经执行。 |
| **IT WAS ACTIVATED** | umber-finch-2.json 或 [umber-finch] worker forked | 有证据表明模块已解锁或激活；但不能单独证明报告已被接受。 |
| **IT RAN** | umber-finch-3.json | 本地记录表明最终报告请求已成功完成。 |
| **NO TRACE FOUND** | 未发现肯定性本地痕迹 | 当前可读取文件中没有匹配痕迹；日志轮换、文件删除或目录不完整都可能造成证据缺失。 |
| **UNCLEAR / COULD NOT CHECK** | 记录损坏、目录无法读取或证据不足 | 没有足够可靠的本地证据得出结论。 |

退出码 0 表示发现了肯定性证据；退出码 1 表示未发现痕迹；退出码 2 表示检查结果不确定。退出码不是风险等级。

## 3. 身份验证分析：本项目没有认证子系统

该仓库是一个**本地诊断工具**，不是账户客户端或远程服务。当前代码中不存在应用登录流程、用户数据库、密码验证、OAuth/OIDC 集成、API Key 交换、Access Token 颁发、Refresh Token 接口或 Bearer Token 验证逻辑。

有些本地数据可能看起来像认证信息，但用途并不相同：

- **fcache 与功能开关 4002574122：**保存 Claude 功能开关最近一次缓存的状态。这属于应用配置，不是 Access Token。
- **cai_glistening_summit.next 和 .last：**这些 LevelDB 项的值可能包含账户标识符。扫描器只提取可识别的时间戳，不打印账户标识符。
- **Umber Finch JSON 记录：**记录可能含有内部值或标识符。读取函数会移除 __internal__ 字段，报告仅显示选定状态和时间，不会输出完整记录内容。

本地仪表板没有登录页面。它绑定到 127.0.0.1，仅接受回环地址和同源本地请求，并且只公开一个固定扫描操作。这属于**本地请求限制，不是用户身份验证**：它不会识别 Windows、macOS 或 Linux 用户，也不能防御已经以当前用户权限运行的恶意进程。

扫描器不会发起出站 HTTP 请求，也不会将本地文件发送给 Anthropic、GitHub、Hamid Yarali 或其他服务。详细内容请阅读[身份验证与请求流程分析](docs/AUTHENTICATION.md)和[安全说明](docs/SECURITY.md)。

## 4. 运行要求

- Python **3.9 或更高版本**。
- 不需要第三方 Python 包；扫描器和仪表板只使用 Python 标准库。
- 扫描时不要求 Claude Desktop 正在运行。
- 正常检查不要求管理员或 Root 权限。

## 5. 命令行运行

### Windows

双击 run_windows.bat，或在命令提示符中运行：

~~~bat
run_windows.bat
~~~

也可以直接运行：

~~~bat
py -3 umber_finch_check.py
~~~

### Linux

~~~bash
chmod +x run_unix.sh
./run_unix.sh
~~~

或运行：

~~~bash
python3 umber_finch_check.py
~~~

### macOS

macOS 使用相同的 Unix 启动脚本：

~~~bash
chmod +x run_unix.sh
./run_unix.sh
~~~

也可以直接运行 Python。在 macOS 上也可以双击 run_macos.command。工具不会扫描 Claude Code 终端目录 ~/.claude；本项目针对的是 Claude Desktop。

### 自定义路径

对于非标准安装或测试配置，可以手动指定目录：

~~~bash
python3 umber_finch_check.py --data-dir "/path/to/Claude" --log-dir "/path/to/Claude/logs"
python3 umber_finch_check.py --app "/path/to/app.asar"
~~~

这些路径只在本机读取，不会上传。

## 6. 启动图形界面

本地网页界面为同一个扫描器提供可视化操作，支持英语、波斯语和简体中文，并适配窄屏设备。

**Windows：**

~~~bat
run_web_windows.bat
~~~

**Linux 和 macOS：**

~~~bash
chmod +x run_web.sh
./run_web.sh
~~~

在 macOS 上也可以双击 run_macos_web.command 启动界面。浏览器将打开：

~~~text
http://127.0.0.1:8765/
~~~

不自动打开浏览器：

~~~bash
python3 web_app.py --no-browser
~~~

更换本地端口：

~~~bash
python3 web_app.py --port 8787
~~~

服务只允许绑定到回环地址。不要通过反向代理公开该服务，不要使用公网隧道，也不要将绑定地址改成 0.0.0.0。

### 界面预览

![Umber Finch Check 本地仪表板预览](docs/images/dashboard-preview.svg)

该图片是**界面设计预览**，不是任何真实设备的扫描结果。用户点击 Run scan 后，仪表板才会显示实际命令行报告。

## 7. 检查的数据

扫描器根据当前操作系统寻找标准目录，只读取本地数据：

| 操作系统 | 主要数据目录 | 主要日志目录 |
|---|---|---|
| macOS | ~/Library/Application Support/Claude | ~/Library/Logs/Claude |
| Windows | LOCALAPPDATA、APPDATA、Microsoft Store 包配置文件及迁移目录 | 对应 Claude 配置文件中的 logs 目录 |
| Linux | XDG_CONFIG_HOME/Claude，或 ~/.config/Claude | 数据目录中的 logs 子目录 |

在 Windows 上，工具还会读取当前用户的包注册表项，以定位 Microsoft Store 安装目录；它不会修改注册表。Windows 仍可能限制对部分 WindowsApps 文件的读取权限。

### Umber Finch 主要记录

| 文件或标记 | 扫描器的解释 |
|---|---|
| umber-finch.json | 当账户级检查开关开启时，在首次请求服务前写入；解释为 STARTED。 |
| [umber-finch] worker forked | 与模块启动相关的日志信息；作为激活证据。 |
| umber-finch-2.json | 后续本地 Attestation 阶段记录；作为激活证据。 |
| umber-finch-3.json | 最终请求成功后保存的记录；解释为 IT RAN。 |
| fcache | 功能开关 4002574122 最近一次本地保存状态；仅供参考，并非完整历史。 |

扫描器还会检查普通日志和 gzip 压缩日志中的版本字符串、仅出现在更新流程中的版本、Umber Finch 日志标记以及其他 Helper 的启动行。其他 Helper 的日志可以帮助判断某个时间段内日志系统是否正常记录。

### Glistening Summit 记录

程序读取 Claude Desktop 本地 LevelDB 中 cai_glistening_summit.next 和 cai_glistening_summit.last 的最新值：

- **next：**可作为该独立检查已启动或计划下一次运行的本地迹象。
- **last：**可作为单点登录后报告已准备的迹象。

这两个值都不能证明服务器接受了报告。输出会刻意隐藏记录值中可能包含的账户标识符。

## 8. 已报告版本及局限

原始研究笔记列出的版本系列：

- 19.28495.x
- 19.39161.0 至 19.39161.7
- 19.56994.x
- 20.3155.0 和 20.3155.1
- 仓库 Issue 另有报告称 20.5529.0 也包含相关组件。

原始 README 指出该模块在 19.39161.8 和 20.3155.2 中被移除；同时也提醒，版本号更高不一定代表组件已移除，因为 20.5529.0 曾被单独报告。该清单来自研究资料，并非厂商保证。日志中出现某个版本字符串，只能说明日志记录过该版本，不能证明模块实际运行。

主要局限：

1. 无法恢复已删除文件、已轮换掉的日志或被 Claude 覆盖的历史功能开关值。
2. 记录缺失不代表报告一定没有发送。
3. 详细痕迹语义主要来自对部分 macOS 构建的逆向分析；其他操作系统应结合程序显示的平台提示理解。
4. 不会检查报告正文，也无法重建发送给服务的数据。
5. 不检查 Claude Code 的 ~/.claude、浏览器中的 claude.ai 网站配置或 Sift 等无关反欺诈脚本。
6. 本项目不是 Anthropic 官方工具，与 Anthropic 没有隶属关系。

## 9. 项目架构

~~~text
用户
  |
  +--> 命令行扫描或打开本地仪表板
          |
          v
   按操作系统发现数据路径
          |
          v
   读取本地应用包与记录
          |
          v
   检查日志和版本痕迹
          |
          v
   读取 Glistening Summit LevelDB 键
          |
          v
   根据证据生成结论
          |
          +--> 终端报告
          +--> 本地网页仪表板
~~~

仪表板请求流程：

~~~text
浏览器
  | GET / 和 POST /api/scan
  v
127.0.0.1 上的 web_app.py
  | 检查本地 Host / Origin
  | 只接受空 JSON 对象
  | 使用 shell=False 启动固定 Python 命令
  v
umber_finch_check.py
  | 读取 Claude Desktop 本地目录
  v
返回 JSON，并在仪表板中以纯文本显示报告
~~~

服务端不会从浏览器接收任意路径、Shell 命令、可执行文件、令牌或凭据。

## 10. 多语言启动器

Python 是**唯一的扫描和证据分析逻辑实现**。仓库还提供其他运行环境的可选启动器：

| 启动器 | 用途 | 要求 |
|---|---|---|
| launchers/node/umber-finch-check.mjs | 启动 Python 扫描器并转发参数和退出码 | Node.js 18+ 与 Python 3.9+ |
| launchers/php/umber_finch_check.php | 通过 PHP proc_open 参数数组启动 Python | PHP 8+ 与 Python 3.9+ |
| launchers/rust/ | 一个不使用 Shell 的 Rust 小程序，用于启动 Python | Rust 工具链与 Python 3.9+ |

这些只是**启动器，不是独立的扫描器实现**。LevelDB、gzip、记录解析和结论规则没有在三种语言中重复实现，从而避免输出不一致和重复维护敏感解析代码。

运行示例：

~~~bash
node launchers/node/umber-finch-check.mjs
php launchers/php/umber_finch_check.php
~~~

构建并运行 Rust 启动器：

~~~bash
cd launchers/rust
cargo run --release
~~~

## 11. 测试与持续集成

运行测试：

~~~bash
python -m unittest discover -s tests -v
python -m unittest -v test_umber_finch_check
~~~

第一条命令运行仪表板安全测试，第二条运行原始扫描器回归测试。GitHub Actions 会在 Ubuntu、macOS 和 Windows 上测试 Python 3.9 至 3.13。

测试使用临时目录和合成记录。不要把个人 Claude 数据放进测试样本。

## 12. 隐私与问题报告

输出可能包含本地路径、应用版本、时间戳以及少量日志片段。公开分享前：

- 删除操作系统用户名和私人目录名。
- 不要附加 umber-finch*.json、fcache、Local Storage 目录、原始 LevelDB 文件或完整 Claude 配置文件。
- 不要分享浏览器 Cookie、会话文件、认证 Header、API Key 或 Access Token。
- 仅分享复现问题所需的最少脱敏文本。

更多信息见[安全说明](docs/SECURITY.md)和[身份验证分析](docs/AUTHENTICATION.md)。

## 13. 作者、来源与许可证

**扩展版本作者与维护者：** Hamid Yarali（حمید یارعلی）  
GitHub：[HamidYaraliOfficial](https://github.com/HamidYaraliOfficial)

原始版本 README 将初始诊断实现和首版说明归功于 Rokas。本扩展版本保留该署名以及研究人员和社区贡献者的致谢。本项目独立运行，与 Anthropic 无隶属关系。

许可证：[Apache License 2.0](LICENSE)。研究来源和致谢见 [SOURCES.md](docs/SOURCES.md)。



## 发布版本、下载与容器包

- **GitHub Releases：**[打开版本发布页](https://github.com/HamidYaraliOfficial/umber-finch-check/releases)。发布工作流会生成 ZIP 源代码包、TAR.GZ 源代码包以及 SHA-256 校验文件。首个稳定版本使用标签 v1.0.0。
- **GitHub Packages：**[打开软件包列表](https://github.com/users/HamidYaraliOfficial/packages?repo_name=umber-finch-check)。本项目在 GitHub Packages 中使用 OCI/Docker 容器镜像，并发布到 GitHub Container Registry（GHCR）。GitHub Packages 不提供兼容 PyPI 的 Python 软件包注册表。
- **容器镜像：**ghcr.io/hamidyaraliofficial/umber-finch-check:main。此方式适用于能够将 Claude Desktop 本地数据和日志目录挂载到容器的 Linux/macOS 用户。跨平台使用仍建议采用原生 BAT/Shell 启动脚本。

软件包工作流成功完成后，拉取镜像：

~~~bash
docker pull ghcr.io/hamidyaraliofficial/umber-finch-check:main
~~~

Linux 示例：

~~~bash
docker run --rm --network none --read-only --cap-drop=ALL --security-opt=no-new-privileges \
  --mount type=bind,source="$HOME/.config/Claude",target=/scan/data,readonly \
  --mount type=bind,source="$HOME/.config/Claude/logs",target=/scan/logs,readonly \
  ghcr.io/hamidyaraliofficial/umber-finch-check:main \
  --data-dir /scan/data --log-dir /scan/logs
~~~

macOS 示例：

~~~bash
docker run --rm --network none --read-only --cap-drop=ALL --security-opt=no-new-privileges \
  --mount type=bind,source="$HOME/Library/Application Support/Claude",target=/scan/data,readonly \
  --mount type=bind,source="$HOME/Library/Logs/Claude",target=/scan/logs,readonly \
  ghcr.io/hamidyaraliofficial/umber-finch-check:main \
  --data-dir /scan/data --log-dir /scan/logs
~~~

这些容器示例只检查已挂载的配置数据与日志目录。容器默认无法看到宿主机安装目录中的 `app.asar`；如需检查该文件，必须单独以只读方式挂载，并传入 `--app /scan/app.asar`。原生启动脚本则会在宿主机上正常发现应用路径。

容器无法读取 Windows 包注册表或 Microsoft Store 安装元数据。在 Windows 上请使用 run_windows.bat 或 run_web_windows.bat。新发布的 GHCR 软件包默认是 Private；如需匿名公共拉取，软件包所有者必须在 Package settings 中将可见性改为 Public。详见[Release 与 Package 发布指南](docs/RELEASES_AND_PACKAGES.md)。

## 贡献者、作者与语言统计

**扩展版本作者与维护者：**[Hamid Yarali（哈米德·亚拉利）](https://github.com/HamidYaraliOfficial)。

当前 GitHub 显示一位贡献者，因为此仓库可见历史中的提交均归属于 Hamid Yarali。原始诊断实现和首版说明在上游 README 中归功于 Rokas；社区测试及研究贡献请参阅 [SOURCES.md](docs/SOURCES.md)。不会通过伪造提交来增加贡献者数量。

GitHub 的 Languages 面板会根据已跟踪的源代码文件自动统计。本项目包含 Python 扫描器、HTML/CSS/JavaScript 仪表板，以及可选的 Node.js、PHP 和 Rust 启动器。启动器调用 Python 扫描器，并不代表存在多套独立的诊断引擎。

