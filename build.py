#!/usr/bin/env python3
"""Build EN / ZH / JA pages from i18n/template.html.

Usage:  python3 build.py
Edit English copy in i18n/template.html, then add/adjust the matching
translation in TRANSLATIONS below. Every English string must be found in the
template, or the build fails (so translations never silently go stale).
"""
from pathlib import Path

ROOT = Path(__file__).parent
TEMPLATE = (ROOT / "i18n" / "template.html").read_text(encoding="utf-8")
BASE = "https://openfabrica.dev"

LANGS = {
    "en": {"path": "/", "out": "public/index.html", "html": "en", "og_locale": "en_US", "og": "/og.png",
           "sans": "", "serif": None},
    "zh": {"path": "/zh/", "out": "public/zh/index.html", "html": "zh-CN", "og_locale": "zh_CN", "og": "/og-zh.png",
           "sans": "'PingFang SC', 'Hiragino Sans GB', 'Noto Sans SC', 'Microsoft YaHei', ",
           "serif": "font-family: 'Instrument Serif', 'Songti SC', 'Noto Serif SC', 'STSong', serif; font-style: normal"},
    "ja": {"path": "/ja/", "out": "public/ja/index.html", "html": "ja", "og_locale": "ja_JP", "og": "/og-ja.png",
           "sans": "'Hiragino Sans', 'Hiragino Kaku Gothic ProN', 'Noto Sans JP', 'Yu Gothic', Meiryo, ",
           "serif": "font-family: 'Instrument Serif', 'Hiragino Mincho ProN', 'Yu Mincho', 'Noto Serif JP', serif; font-style: normal"},
}

# (english, chinese, japanese, mode)  mode "node" = text node >…<, "raw" = exact substring everywhere
T = [
    # ---------- head ----------
    ("OpenFabrica — Open-source native apps &amp; developer tools for makers",
     "OpenFabrica — 为创造者打造的开源原生应用与开发者工具",
     "OpenFabrica — つくる人のためのオープンソース・ネイティブアプリと開発者ツール", "raw"),
    ("OpenFabrica is an open-source workshop building native desktop apps, developer tools and local-first software: Aster terminal, Glimmer input method, MailFabrica and more.",
     "OpenFabrica 是一个开源工坊，打造原生桌面应用、开发者工具和本地优先软件：Aster 终端、Glimmer 微明输入法、MailFabrica 邮件客户端等。",
     "OpenFabrica は、ネイティブデスクトップアプリ、開発者ツール、ローカルファーストなソフトウェアをつくるオープンソース工房です。Aster ターミナル、Glimmer 入力メソッド、MailFabrica など。", "raw"),
    ("OpenFabrica — Tools for makers, crafted in the open.",
     "OpenFabrica — 为创造者造工具，每一行都公开。",
     "OpenFabrica — つくる人のための道具を、オープンに。", "raw"),
    ("OpenFabrica — Tools for makers, crafted in the open",
     "OpenFabrica — 为创造者造工具，每一行都公开",
     "OpenFabrica — つくる人のための道具を、オープンに", "raw"),
    ("Native desktop apps, developer tools and local-first software, built in the open on GitHub.",
     "原生桌面应用、开发者工具和本地优先软件，全部在 GitHub 上公开打造。",
     "ネイティブデスクトップアプリ、開発者ツール、ローカルファーストなソフトウェアを GitHub でオープンに開発。", "raw"),
    ('"inLanguage": "en"', '"inLanguage": "zh-CN"', '"inLanguage": "ja"', "raw"),

    # ---------- nav ----------
    ("Skip to content", "跳到正文", "本文へスキップ", "node"),
    ("Projects", "项目", "プロジェクト", "node"),
    ("Principles", "理念", "理念", "node"),
    ("FAQ", "常见问题", "よくある質問", "node"),
    ("Maker", "作者", "つくり手", "node"),

    # ---------- hero ----------
    ("OPEN SOURCE WORKSHOP", "开源工坊", "オープンソース工房", "raw"),
    (">Tools for makers, crafted <", ">为创造者造工具，<br><", ">つくる人の<br>道具を、<", "raw"),
    ("in the open.", "每一行都公开。", "オープンに。", "node"),
    ("OpenFabrica builds native desktop apps, developer tools and local-first software for makers, builders and creatives. Every line of code is public on GitHub.",
     "OpenFabrica 为创客、开发者和创作者打造原生桌面应用、开发者工具和本地优先软件。所有代码都公开在 GitHub 上。",
     "OpenFabrica は、メイカー・開発者・クリエイターのために、ネイティブデスクトップアプリ、開発者ツール、ローカルファーストなソフトウェアをつくっています。コードはすべて GitHub で公開しています。", "node"),
    (">Browse projects\n", ">浏览项目\n", ">プロジェクトを見る\n", "raw"),

    # ---------- projects ----------
    ("[01] PROJECTS", "[01] 项目", "[01] プロジェクト", "node"),
    (">On the <", ">正在<", ">いま<", "raw"),
    (">workbench<", ">打磨<", ">つくっている<", "raw"),
    ("</span></h2>\n</div>\n<p style=\"margin: 0; max-width: 360px",
     "</span>的作品</h2>\n</div>\n<p style=\"margin: 0; max-width: 360px",
     "</span>もの</h2>\n</div>\n<p style=\"margin: 0; max-width: 360px", "raw"),
    ("Projects under the OpenFabrica org, plus personal repos that are moving in soon.",
     "OpenFabrica 组织下的项目，以及即将迁入的个人仓库。",
     "OpenFabrica オーガニゼーションのプロジェクトと、近日移行予定の個人リポジトリ。", "node"),
    ("One native macOS workspace for your terminal, files and previews. Pure AppKit on the Ghostty engine — recursive splits, SSH workspaces, and live status for Claude Code and Codex sessions.",
     "一个原生 macOS 工作区，终端、文件和预览都在同一个窗口里。纯 AppKit 构建，基于 Ghostty 引擎，支持递归分屏、SSH 工作区，并实时显示 Claude Code 和 Codex 会话状态。",
     "ターミナル、ファイル、プレビューをひとつにまとめたネイティブ macOS ワークスペース。Ghostty エンジンで動く純 AppKit 製で、再帰的な分割、SSH ワークスペース、Claude Code / Codex セッションのライブステータスに対応。", "node"),
    ("TERMINAL", "终端", "ターミナル", "node"),
    ("AGENT WORKFLOWS", "AGENT 工作流", "エージェント連携", "node"),
    ("A cross-platform input method. Type a whole sentence of pinyin, let a local model rerank, with a gloss in the language you're learning. No uploads, no accounts.",
     "跨平台输入法。整句输入拼音，由本地模型重新排序候选词，还会附上你正在学习的语言的释义。不上传数据，无需账号。",
     "クロスプラットフォームの入力メソッド。ピンインを文単位で入力すると、ローカルモデルが候補を並べ替え、学習中の言語での訳も表示。アップロードなし、アカウント不要。", "node"),
    ("A desktop workspace where teams work alongside AI agents. Electron app and Next.js web app from one monorepo.",
     "团队与 AI Agent 协同工作的桌面工作台。Electron 桌面端和 Next.js Web 端出自同一个 monorepo。",
     "チームが AI エージェントと並んで働くためのデスクトップワークスペース。Electron アプリと Next.js Web アプリをひとつの monorepo から提供。", "node"),
    ("DESKTOP + WEB", "桌面 + WEB", "デスクトップ + WEB", "node"),
    ("→ MOVING TO ORG", "→ 即将迁入组织", "→ 組織へ移行予定", "node"),
    ("A local-only to-do app for macOS in pure AppKit. Areas, projects, quick entry, and import from Things 3.",
     "纯 AppKit 构建的 macOS 本地待办应用。支持区域、项目、快速录入，可从 Things 3 导入。",
     "純 AppKit 製の、ローカル専用 macOS ToDo アプリ。エリア、プロジェクト、クイック入力、Things 3 からのインポートに対応。", "node"),
    (">Ship v0.3 build<", ">发布 v0.3 版本<", ">v0.3 をリリース<", "raw"),
    (">Review Things import<", ">检查 Things 导入<", ">Things の取り込みを確認<", "raw"),
    (">Write release notes<", ">写发布说明<", ">リリースノートを書く<", "raw"),
    ("Find what's eating your Mac's disk and clear it out — caches, build leftovers, forgotten downloads.",
     "找出占满 Mac 磁盘的东西并清理掉：缓存、构建残留、被遗忘的下载文件。",
     "Mac のディスクを圧迫しているものを見つけて片づけます。キャッシュ、ビルドの残骸、忘れられたダウンロードなど。", "node"),
    ("A native desktop email client with HTML rendering and theme-based grouping — the Foxmail workflow, rebuilt in Rust.",
     "原生桌面邮件客户端，支持 HTML 渲染和按主题分组，用 Rust 重写 Foxmail 式的工作流。",
     "HTML 表示とテーマ別グルーピングを備えたネイティブデスクトップメールクライアント。Foxmail 流のワークフローを Rust で再構築。", "node"),
    (">Release notes<", ">发布说明<", ">リリースノート<", "raw"),
    (">Weekly digest<", ">每周摘要<", ">週刊ダイジェスト<", "raw"),
    (">Invoice #0420<", ">发票 #0420<", ">請求書 #0420<", "raw"),
    ("PROJECTS", "项目", "プロジェクト", "node"),
    ("READING", "阅读", "読みもの", "node"),
    ("FINANCE", "财务", "経理", "node"),
    ("P.08 — Early stage", "P.08 — 早期阶段", "P.08 — 初期段階", "node"),
    ("In the workshop", "工坊里的新项目", "工房で制作中", "node"),
    ("Early-stage repos taking shape in public. Watch the org to follow along.",
     "仍在早期、正在公开成形的仓库。关注组织即可跟进。",
     "公開しながら形になりつつある初期段階のリポジトリ。オーガニゼーションをウォッチして追いかけてください。", "node"),

    # ---------- principles ----------
    ("[02] PRINCIPLES", "[02] 理念", "[02] 理念", "node"),
    (">How things get <", ">我们<", ">ここでの<", "raw"),
    (">made<", ">怎么做<", ">ものづくり<", "raw"),
    ("</span> here</h2>", "</span>东西</h2>", "</span></h2>", "raw"),
    ("Native first", "原生优先", "ネイティブ優先", "node"),
    ("AppKit on the Mac, Rust where it counts. Apps that feel at home on your machine, not a browser in disguise.",
     "Mac 上用 AppKit，关键处用 Rust。应用就该像本地应用，而不是套了壳的浏览器。",
     "Mac では AppKit、要所では Rust。ブラウザの仮装ではなく、マシンになじむアプリを。", "node"),
    ("Local first", "本地优先", "ローカルファースト", "node"),
    ("Your data stays on your disk. No forced accounts, no silent uploads — cloud features are opt-in.",
     "数据留在你自己的硬盘上。不强制注册，不偷偷上传，云功能都由你决定是否开启。",
     "データはあなたのディスクに。アカウントの強制も、勝手なアップロードもありません。クラウド機能はオプトインです。", "node"),
    ("Open by default", "默认开源", "デフォルトでオープン", "node"),
    ("Source, issues and roadmaps live on GitHub. Fork it, fix it, ship your own version.",
     "源码、Issue 和路线图都在 GitHub 上。欢迎 Fork、修改，发布你自己的版本。",
     "ソース、Issue、ロードマップは GitHub に。フォークして、直して、自分の版を出してください。", "node"),
    ("Built with agents", "与 AI Agent 协作", "エージェントと共につくる", "node"),
    ("A small crew working alongside AI coding agents, out in the open — agent instructions ship in the repo.",
     "一个与 AI 编程 Agent 并肩工作的小团队，过程全部公开，Agent 指令文件就放在仓库里。",
     "AI コーディングエージェントと肩を並べる小さなチーム。すべてオープンに、エージェント向けの指示ファイルもリポジトリに同梱しています。", "node"),

    # ---------- FAQ (visible + JSON-LD) ----------
    ("[03] FAQ", "[03] 常见问题", "[03] よくある質問", "node"),
    (">Questions, <", ">常见<", ">よくある<", "raw"),
    (">answered<", ">问答<", ">質問<", "raw"),
    ("What is OpenFabrica?", "OpenFabrica 是什么？", "OpenFabrica とは？", "raw"),
    ("OpenFabrica is an open-source GitHub organization (github.com/OpenFabrica) that builds native desktop apps, developer tools and local-first software for makers, builders and creatives. Its projects include Aster, Glimmer, MailFabrica, Cortex, Shishi and Tidy.",
     "OpenFabrica 是一个开源 GitHub 组织（github.com/OpenFabrica），为创客、开发者和创作者打造原生桌面应用、开发者工具和本地优先软件。项目包括 Aster、Glimmer 微明、MailFabrica、Cortex、拾事 Shishi 和 Tidy。",
     "OpenFabrica は、メイカー・開発者・クリエイターのためにネイティブデスクトップアプリ、開発者ツール、ローカルファーストなソフトウェアをつくるオープンソースの GitHub オーガニゼーション（github.com/OpenFabrica）です。Aster、Glimmer、MailFabrica、Cortex、Shishi（拾事）、Tidy などのプロジェクトがあります。", "raw"),
    ("What is Aster?", "Aster 是什么？", "Aster とは？", "raw"),
    ("Aster is a native macOS terminal workspace written in Swift and AppKit and powered by the Ghostty terminal engine. It combines terminals, a file browser, an editor and previews in one window, with tabs, recursive splits, SSH workspaces and status tracking for Claude Code and Codex sessions. It is MIT-licensed and needs macOS 14 or later.",
     "Aster 是用 Swift 和 AppKit 编写、基于 Ghostty 终端引擎的原生 macOS 终端工作区。它把终端、文件浏览器、编辑器和预览放在同一个窗口里，支持标签页、递归分屏、SSH 工作区，并能追踪 Claude Code 和 Codex 会话状态。采用 MIT 协议，需要 macOS 14 及以上版本。",
     "Aster は Swift と AppKit で書かれ、Ghostty ターミナルエンジンで動くネイティブ macOS ターミナルワークスペースです。ターミナル、ファイルブラウザ、エディタ、プレビューをひとつのウィンドウにまとめ、タブ、再帰的な分割、SSH ワークスペース、Claude Code / Codex セッションのステータス表示に対応しています。MIT ライセンスで、macOS 14 以降が必要です。", "raw"),
    ("What is Glimmer?", "Glimmer 微明是什么？", "Glimmer（微明）とは？", "raw"),
    ("Glimmer (微明) is a cross-platform input method written in Rust, derived from Qingjian. You can type a whole sentence of pinyin while a local model reranks candidates, and see a short translation in the language you are learning. It runs on macOS, Windows and Linux, uploads nothing, and is licensed GPL-3.0-or-later.",
     "Glimmer 微明是用 Rust 编写的跨平台输入法，源自青简。可以整句输入拼音，由本地模型对候选词重新排序，并在候选旁显示你正在学习的语言的简短释义。支持 macOS、Windows 和 Linux，不上传任何数据，采用 GPL-3.0-or-later 协议。",
     "Glimmer（微明）は Rust で書かれたクロスプラットフォームの中国語入力メソッドで、青簡（Qingjian）から派生しました。ピンインを文単位で入力するとローカルモデルが候補を並べ替え、学習中の言語での短い訳も表示します。macOS・Windows・Linux に対応し、データは一切アップロードしません。ライセンスは GPL-3.0-or-later です。", "raw"),
    ("Which platforms do the projects support?", "这些项目支持哪些平台？", "対応プラットフォームは？", "raw"),
    ("Aster, Shishi and Tidy are macOS apps. Glimmer targets macOS, Windows and Linux. MailFabrica is a Rust desktop email client, and Cortex ships as both an Electron desktop app and a Next.js web app.",
     "Aster、拾事和 Tidy 是 macOS 应用。Glimmer 支持 macOS、Windows 和 Linux。MailFabrica 是 Rust 编写的桌面邮件客户端，Cortex 同时提供 Electron 桌面端和 Next.js Web 端。",
     "Aster、Shishi、Tidy は macOS アプリです。Glimmer は macOS・Windows・Linux に対応。MailFabrica は Rust 製のデスクトップメールクライアント、Cortex は Electron デスクトップアプリと Next.js Web アプリの両方で提供されます。", "raw"),
    ("Is the code free to use?", "代码可以免费使用吗？", "コードは無料で使えますか？", "raw"),
    ("All source code is public on GitHub. Each project carries its own license: Aster is MIT and Glimmer is GPL-3.0-or-later. Check the LICENSE file in each repository for details.",
     "所有源码都公开在 GitHub 上。每个项目有各自的开源协议：Aster 为 MIT，Glimmer 为 GPL-3.0-or-later。具体请查看各仓库的 LICENSE 文件。",
     "ソースコードはすべて GitHub で公開しています。ライセンスはプロジェクトごとに異なり、Aster は MIT、Glimmer は GPL-3.0-or-later です。詳しくは各リポジトリの LICENSE ファイルをご確認ください。", "raw"),
    ("How can I contribute?", "如何参与贡献？", "どうやって貢献できますか？", "raw"),
    ("Star a repository, open an issue or send a pull request on GitHub. Contributions of every size are welcome, from typo fixes to new features.",
     "在 GitHub 上点 Star、提 Issue 或发 Pull Request 都可以。从修正错别字到新功能，任何大小的贡献都欢迎。",
     "GitHub でリポジトリに Star をつける、Issue を立てる、プルリクエストを送る、どれも歓迎です。誤字の修正から新機能まで、どんな大きさの貢献でも大歓迎です。", "raw"),
    ("Who maintains OpenFabrica?", "谁在维护 OpenFabrica？", "誰が運営していますか？", "raw"),
    ("OpenFabrica was started by Mike (@daveylan2 on X, rambocode on GitHub), an engineer who writes about AI developer tools, vibe coding and open source at AI SOP Lab.",
     "OpenFabrica 由 Mike 发起（X：@daveylan2，GitHub：rambocode）。他是一名工程师，在 AI SOP Lab 分享 AI 开发工具、Vibe Coding 和开源相关内容。",
     "OpenFabrica は Mike（X：@daveylan2、GitHub：rambocode）がはじめました。AI SOP Lab で AI 開発ツール、バイブコーディング、オープンソースについて発信しているエンジニアです。", "raw"),

    # ---------- join / maker ----------
    ("[04] JOIN IN", "[04] 参与", "[04] 参加する", "node"),
    (">Pull up a stool. <", ">搬个凳子坐下。<", ">椅子を引いて、どうぞ。<", "raw"),
    (">The workshop is open.<", ">工坊开门了。<", ">工房は開いています。<", "raw"),
    ("Star a repo, open an issue, send a pull request. Contributions of every size are welcome.",
     "点个 Star、提个 Issue、发个 Pull Request，再小的贡献也欢迎。",
     "Star、Issue、プルリクエスト。どんな大きさの貢献も歓迎です。", "node"),
    ("Follow on GitHub", "在 GitHub 关注", "GitHub でフォロー", "node"),
    ("Try Aster", "试试 Aster", "Aster を試す", "node"),
    ("Started by Mike", "由 Mike 发起", "Mike がはじめました", "node"),
    ("Engineer and tinkerer. Writes about AI dev tools, vibe coding and open source.",
     "工程师，爱折腾。在 AI SOP Lab 分享 AI 开发工具、Vibe Coding 和开源。",
     "エンジニアで、いじり好き。AI SOP Lab で AI 開発ツール、バイブコーディング、オープンソースについて発信しています。", "node"),
]


def build(code: str) -> str:
    cfg = LANGS[code]
    s = TEMPLATE
    url = BASE + cfg["path"]
    s = s.replace('<html lang="en">', f'<html lang="{cfg["html"]}">', 1)
    s = s.replace('<link rel="canonical" href="https://openfabrica.dev/">', f'<link rel="canonical" href="{url}">', 1)
    s = s.replace('<meta property="og:url" content="https://openfabrica.dev/">', f'<meta property="og:url" content="{url}">', 1)
    s = s.replace('content="en_US">', f'content="{cfg["og_locale"]}">', 1)
    s = s.replace('https://openfabrica.dev/og.png', BASE + cfg["og"])
    s = s.replace("{{CJK_SANS}}", cfg["sans"])
    s = s.replace(f'data-l="{code}">', f'data-l="{code}" aria-current="page">', 1)
    if code == "en":
        return s
    if cfg["serif"]:
        s = s.replace("font-family: 'Instrument Serif', Georgia, serif; font-style: italic", cfg["serif"])
    idx = 1 if code == "zh" else 2
    for row in T:
        en, tr, mode = row[0], row[idx], row[3]
        old, new = (f">{en}<", f">{tr}<") if mode == "node" else (en, tr)
        if old not in s:
            raise SystemExit(f"[{code}] not found in template: {old[:80]!r}")
        s = s.replace(old, new)
    return s


if __name__ == "__main__":
    for code, cfg in LANGS.items():
        out = ROOT / cfg["out"]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build(code), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))
