# Research sources, provenance and acknowledgements

## Attribution

The source README credited the initial diagnostic implementation and write-up to **Rokas**. This repository's expanded edition is created and maintained by **Hamid Yarali**. The expanded work adds the dashboard, launchers, multilingual documentation, local-request restrictions and automated tests. It retains the upstream attribution and research/community credits below.

This project is independent and is not affiliated with Anthropic.

## Research and technical sources

- [LiteLoaderCC — Claude risk control report](https://github.com/LiteLoaderCC/claude-risk-control-report)
- [LiteLoaderCC — Umber Finch conclusions](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md)
- [B1anYu — Claude telemetry audit](https://github.com/B1anYu/claude-telemetry-audit)
- [SteamDB — Claude Desktop Umber Finch device check](https://steamdb.com/en/ai/claude-desktop-umber-finch-device-check)
- [ZeroTB — Claude Desktop Umber Finch device-check analysis](https://www.zerotb.ai/blogs/claude-desktop-umber-finch-device-check-soc-2/)
- [XenoSpectrum — Claude Desktop device-check test](https://xenospectrum.com/en/claude-desktop-device-check-test/)
- [AI Game Dev — device-fingerprinting investigation](https://ai-game.dev/blog/claude-desktop-device-fingerprinting-game-developers)
- [Kingy AI — Umber Finch on macOS](https://kingy.ai/blog/claude-desktop-umber-finch-mac/)
- [Sulat — Claude Desktop device-check Linux investigation](https://news.sulat.com/2026/12/28/claude-desktop-device-check/)
- [Anthropic support — removal of a fraud-prevention test](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)

These references are research inputs, not a guarantee that every application version or platform behaves identically. The scanner's interpretation is intentionally limited to the local traces it can observe.

## Build hashes recorded in the upstream research notes

| Version | Source recorded upstream | SHA-256 |
|---|---|---|
| 20.3155.1 | [Anthropic download](https://downloads.claude.ai/releases/darwin/universal/20.3155.1/Claude-36341367c8cb1f07dc05a61b28902830e86018f4.zip) | 0b9b6cd05c500d56c5bb2ac48a2fdbd3e13206d7e8577eb3d49cef2da717bea4 |
| 19.56994.1 | [GitHub mirror](https://github.com/aikeyword/claude-desktop-here/releases/tag/claude-desktop-v19.56994.1) | 078c6bf89f18f7174b26f31be14d6e5671c6d6ffc8ff56f40f096a74af9126d2 |
| 19.39161.7 | [Anthropic download](https://downloads.claude.ai/releases/darwin/universal/19.39161.7/Claude-8886f361d995f1da5d3c7526d77094a0002371a4.dmg) | 02f2ab921bc767814b2783ba1282dc71460aeef02cc5bb8e1c53cb75e3c9fe72 |
| 19.39161.4 | [GitHub mirror](https://github.com/aikeyword/claude-desktop-here/releases/tag/claude-desktop-v19.39161.4) | 8cc99938dbd1f247a3be4ba34b5f264b33d8656a12e4126a0ecfbd7fb454dee2 |
| 19.39161.1 | [GitHub mirror](https://github.com/aikeyword/claude-desktop-here/releases/tag/claude-desktop-v19.39161.1) | 28ee00ba2a242701284fff21d22f100a1d3f464a3398310d058bd3ba7d784507 |
| 19.28495.1 | [GitHub mirror](https://github.com/aikeyword/claude-desktop-here/releases/tag/claude-desktop-v19.28495.1) | 6239450fffb2a35dbaf8fb0980939da09f403fdaf211896263d9da17af4e0721 |

The upstream README reported that Uptodown also listed matching hashes for 20.3155.1 and 19.39161.4. The hashes above are transcribed from the original repository's research notes; this extension did not independently download and verify those installers.

## Community contributions previously acknowledged upstream

The original README thanked the following people for testing, path discovery, version parsing or shared reports:

- MatthewPDingle and DeltaCorvi — Windows testing and fixes.
- h4nkyn — additional Windows data-folder discovery.
- ghulqdev — Windows log-version parsing issues.
- KingNeville — an additional reported version.
- ablears, shshshEBAS, simonf00, Gunnar2019, johnnyfivepi, jimmykl, romanboy, copperlynx and NPap0 — shared findings and issue reports.
- WildVariable — discovery/research credit recorded by the upstream README.

## Additional news coverage links

The original README also linked the following coverage and public discussion:

- [BleepingComputer — Anthropic removes a system scanner after privacy backlash](https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/)
- [Tom's Hardware — Anthropic disables a Claude Desktop device-inspection test](https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropic-disables-hidden-claude-desktop-device-inspection-test-following-spyware-accusations-umber-finch-component-could-tally-keypresses-check-open-ports-and-scan-hardware-to-detect-misuse)
- [The Next Web — Claude Desktop hidden device check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)
- [Decrypt — Claude Desktop device inspection coverage](https://decrypt.co/385700/claude-desktop-spyware-keystrokes-scan-pc-anthropic)
- [XDA — Claude Desktop device inspection coverage](https://www.xda-developers.com/people-are-accusing-claude-of-spying-on-their-computers-as-anthropic-removes-test-code-to-catch-resellers/)
- [Hacker News discussion](https://news.ycombinator.com/item?id=51080837)

Please consult the linked upstream discussions for the context and scope of each contribution.
