# Umber Finch Check｜本地痕迹检查工具

**用于检查 Claude Desktop 中 Umber Finch 与 Glistening Summit 本地痕迹的离线、只读诊断工具。**

[English](../README.md) · [فارسی](README.fa.md) · [简体中文](README.zh-CN.md)

![仪表板预览](images/dashboard-preview.svg)

> **扩展版本作者与维护者：Hamid Yarali（哈米德·亚拉利）。**  
> 本版本增加了本地可视化界面、三语文档、跨平台启动脚本、安全说明和自动化测试，同时保留原始诊断工作及研究人员的署名。详见[来源与致谢](SOURCES.md)。

---

## 1. 项目功能

Umber Finch Check 会检查 Claude Desktop 的本地应用文件、保存记录、运行日志和本地存储痕迹，以寻找与两种已报告设备检查机制有关的证据：

- **Umber Finch：**主要检查对象。工具检查三个本地 JSON 记录、模块启动日志、应用日志中的版本信息，以及远程功能开关在本地缓存中的最近状态。
- **Glistening Summit：**独立的辅助指示，与 Claude 网页代码中的一项检查有关。工具读取 Local Storage/leveldb 中的两个键，并单独显示可识别的时间戳。该结果不会改变 Umber Finch 的主要结论。

本项目旨在帮助设备所有者理解本机现存证据能够支持什么结论。它不会还原报告正文，不会证明报告包含了哪些具体数据，也不会把本地记录缺失当作该检查从未运行的证明。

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

扫描器不会发起出站 HTTP 请求，也不会将本地文件发送给 Anthropic、GitHub、Hamid Yarali 或其他服务。详细内容请阅读[身份验证与请求流程分析](AUTHENTICATION.md)和[安全说明](SECURITY.md)。

## 4. 运行要求

- Python **3.9 或更高版本**。
- 也可以直接从 Git 仓库安装命令行工具：

~~~bash
python -m pip install git+https://github.com/HamidYaraliOfficial/umber-finch-check.git
umber-finch-check --help
~~~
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

![Umber Finch Check 本地仪表板预览](images/dashboard-preview.svg)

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

更多信息见[安全说明](SECURITY.md)和[身份验证分析](AUTHENTICATION.md)。

## 13. 作者、来源与许可证

**扩展版本作者与维护者：** Hamid Yarali（حمید یارعلی）  
GitHub：[HamidYaraliOfficial](https://github.com/HamidYaraliOfficial)

原始版本 README 将初始诊断实现和首版说明归功于 Rokas。本扩展版本保留该署名以及研究人员和社区贡献者的致谢。本项目独立运行，与 Anthropic 无隶属关系。

许可证：[Apache License 2.0](../LICENSE)。研究来源和致谢见 [SOURCES.md](SOURCES.md)。
