#!/usr/bin/env python3
"""Build EN / ZH / JA home pages from i18n/template.html and games pages from games.py.

Usage:  python3 build.py
Edit English copy in i18n/template.html, then add/adjust the matching
translation in T below. Every English string must be found in the template,
or the build fails (so translations never silently go stale).
"""
import re
from hashlib import sha256
from pathlib import Path

from games import BASE, games_path, render_games_page

ROOT = Path(__file__).parent
TEMPLATE = (ROOT / "i18n" / "template.html").read_text(encoding="utf-8")

LANGS = {
    "en": {"path": "/", "out": "public/index.html", "html": "en", "og_locale": "en_US", "og": "/og.png"},
    "zh": {"path": "/zh/", "out": "public/zh/index.html", "html": "zh-CN", "og_locale": "zh_CN", "og": "/og-zh.png"},
    "ja": {"path": "/ja/", "out": "public/ja/index.html", "html": "ja", "og_locale": "ja_JP", "og": "/og-ja.png"},
}

# (english, chinese, japanese, mode)  mode "node" = >text<, "raw" = exact substring everywhere
T = [
    # ---------- head ----------
    ("OpenFabrica — Open-source native apps &amp; developer tools for makers",
     "OpenFabrica — 为创造者打造的开源原生应用与开发者工具",
     "OpenFabrica — つくる人のためのオープンソース・ネイティブアプリと開発者ツール", "raw"),
    ("OpenFabrica is an open-source workshop building native desktop apps, developer tools and local-first software: Aster terminal, Glimmer input method, Cortex, Piesi, MailFabrica, Tandem and more.",
     "OpenFabrica 是一个开源工坊，打造原生桌面应用、开发者工具和本地优先软件：Aster 终端、Glimmer 微明输入法、Cortex、Piesi、MailFabrica、Tandem 等。",
     "OpenFabrica は、ネイティブデスクトップアプリ、開発者ツール、ローカルファーストなソフトウェアをつくるオープンソース工房です。Aster、Glimmer、Cortex、Piesi、MailFabrica、Tandem など。", "raw"),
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
    ("Skip to content", "跳至正文", "本文へスキップ", "node"),
    ("Flagships", "旗舰项目", "フラッグシップ", "node"),
    ("Games", "游戏", "ゲーム", "node"),
    ("\"/games/\"", "\"/zh/games/\"", "\"/ja/games/\"", "raw"),
    ("Games — One-minute browser games", "小游戏 — 一分钟一局的网页小游戏", "ゲーム — 1 分で遊べるブラウザゲーム", "node"),
    ("Tools", "实用工具", "実用ツール", "node"),
    ("All Repos", "全部仓库", "全リポジトリ", "node"),
    ("Skills Guide", "Skill 整理", "Skill まとめ", "node"),
    ("Principles", "理念", "理念", "node"),
    ("FAQ", "常见问题", "よくある質問", "node"),
    ("Maker", "关于", "つくり手", "node"),

    # ---------- hero ----------
    ("OPEN SOURCE WORKSHOP", "开源工坊", "オープンソース工房", "node"),
    ("Tools for makers,", "为创造者造工具，", "つくる人のために、", "node"),
    ("native software", "把原生软件", "ネイティブの道具を", "node"),
    ("<span>in the open</span><span class=\"accent\">.</span>",
     "<span>公开打造</span><span class=\"accent\">。</span>",
     "<span>オープンに</span><span class=\"accent\">。</span>", "raw"),
    ('<span class="accent">.</span></h2>', '<span class="accent">。</span></h2>', '<span class="accent">。</span></h2>', "raw"),
    ("OpenFabrica builds native desktop apps, developer tools and local-first software for makers, builders and creatives. Built with AppKit, Rust and Go — every line public on GitHub.",
     "OpenFabrica 为创客、开发者和创作者打造原生桌面应用、开发者工具与本地优先软件。纯 AppKit、Rust 与 Go 构建，每一行代码都在 GitHub 公开。",
     "OpenFabrica は、メイカー・開発者・クリエイターのためにネイティブデスクトップアプリ、開発者ツール、ローカルファーストなソフトウェアをつくっています。AppKit・Rust・Go 製、すべて GitHub で公開。", "node"),
    ("Enter the workshop", "走进开源工坊", "工房をのぞく", "node"),
    ("Featured tools", "实用工具", "実用ツール", "node"),
    ("Quick jump", "速查", "クイック検索", "node"),
    ("Started by", "由", "発起人：", "node"),
    ("— built in the open alongside AI agents and the community.",
     "发起，与 AI Agent 及开源社区并肩打造。",
     "— AI エージェントとコミュニティと共にオープンに開発。", "node"),
    ("Pause motion", "暂停动效", "動きを止める", "node"),
    ("RUST · LOCAL IME", "RUST · 离线重排输入法", "RUST · ローカル IME", "node"),
    ("RUST CORE · ARCHIVER", "RUST 核心 · 原生压缩工具", "RUST コア · 圧縮解凍", "node"),
    ("⌘ + NATIVE CRAFT", "⌘ + 原生工艺", "⌘ + ネイティブ品質", "node"),
    ("No browser shells, no forced accounts — fast tools built to live on your local disk.",
     "不套浏览器外壳，不强制账号，把趁手的软件做到本地硬盘里。",
     "ブラウザの仮装も強制ログインもなし。手元のディスクで軽快に動く道具を。", "node"),
    ("Scroll to explore", "往下探索", "下へスクロール", "node"),

    # ---------- 01 flagship: Aster ----------
    ("01 / FLAGSHIPS", "01 / 旗舰项目", "01 / フラッグシップ", "node"),
    ("Flagship native desktop apps", "核心原生桌面主力", "コア・ネイティブデスクトップ", "node"),
    ("One native window for your terminal, files and previews.",
     "一个原生窗口，装下终端、文件与预览。",
     "ターミナル、ファイル、プレビューをひとつのネイティブウィンドウに。", "node"),
    ("Pure Swift and AppKit on the Ghostty terminal engine. Run Claude Code on the left, split a test runner on the right, and watch live session badges when an agent needs your input. Recursive splits and native SSH workspaces built in.",
     "纯 Swift 与 AppKit 构建、基于 Ghostty 终端引擎的原生 macOS 工作区。左边让 Claude Code 改代码，右边分一个终端跑测试，在标签页实时看见何时需要你输入。支持递归分屏与 SSH 工作区。",
     "純 Swift + AppKit と Ghostty エンジンで動くネイティブ macOS ワークスペース。左で Claude Code にコードを書かせ、右でテストを走らせ、入力待ちはタブで即座に把握。再帰分割と SSH ワークスペースにも対応。", "node"),
    ("Visit aster.foo", "访问 aster.foo", "aster.foo を開く", "node"),
    ("GitHub source", "GitHub 源码", "GitHub ソース", "node"),
    ("Artwork", "视觉主图", "ビジュアル", "node"),
    ("Split view", "分屏交互", "分割デモ", "node"),
    ("01 Splits", "01 递归分屏", "01 再帰分割", "node"),
    ("02 Agents", "02 Agent 状态", "02 エージェント", "node"),
    ("03 SSH", "03 SSH 工作区", "03 SSH", "node"),
    ("Recursive horizontal &amp; vertical splits", "横向 / 纵向无限递归分屏", "縦横に自在な再帰分割", "node"),
    ("Live tab indicator when input is needed", "标签页实时提示等待输入", "入力待ちをタブでリアルタイム通知", "node"),
    ("Aster · Native macOS terminal workspace (Apple Silicon)",
     "Aster · 原生 macOS 终端工作区（Apple 芯片 Mac）",
     "Aster · ネイティブ macOS ターミナルワークスペース（Apple シリコン対応）", "node"),
    ("Pure Swift + AppKit powered by the Ghostty engine",
     "纯 Swift + AppKit 构建，基于 Ghostty 引擎",
     "純 Swift + AppKit 製、Ghostty エンジン搭載", "node"),
    ("Recursive splits for terminals, files, editor and previews",
     "终端、文件树、编辑器与预览同窗递归分屏",
     "ターミナル・ファイル・エディタ・プレビューを同窓で再帰分割", "node"),
    ("SSH workspaces + live Claude Code &amp; Codex status",
     "SSH 工作区 + Claude Code / Codex 会话状态",
     "SSH ワークスペース + Claude Code / Codex ライブ状態追跡", "node"),

    # ---------- 01B Glimmer ----------
    ("More than typing characters.", "输入的不只是文字。", "文字を打つだけではない。", "node"),
    ("A cross-platform pinyin input method written in Rust. Type whole sentences with local small-model reranking, and see a subtle translation gloss beside each candidate in the language you are learning — no pop-up quizzes, no interruptions. Unfamiliar words highlight in orange and fade once learned.",
     "微明是一个用 Rust 写的拼音输入法，整句输入，候选由本机小模型重排。打字时，候选词旁多一条你正在学的语言的译词，不打断，不弹题。生词标橙，看熟自动变灰。",
     "Rust で書かれたクロスプラットフォームのピンイン入力メソッド。文単位で入力しローカル小型モデルで候補を並べ替え、学習中の言語の訳を候補横にさりげなく表示。未習語はオレンジで強調され、慣れると自然に馴染みます。", "node"),
    ("All local<span>·</span>One language at a time<span>·</span>Adapts to you<span>·</span>macOS / Windows / Linux",
     "全在本机<span>·</span>一次一种语言<span>·</span>越用越顺<span>·</span>macOS / Windows / Linux",
     "完全ローカル<span>·</span>一度に一言語<span>·</span>使うほど馴染む<span>·</span>macOS / Windows / Linux", "raw"),
    ("Visit glimmerinput.app", "访问 glimmerinput.app", "glimmerinput.app を開く", "node"),
    ("GitHub source ↗", "GitHub 源码 ↗", "GitHub ソース ↗", "node"),
    ("Auto · wei'm", "自动打字 · wei'm", "自動入力 · wei'm", "node"),
    ("kai'fa · English", "kai'fa · 学英语", "kai'fa · 英語", "node"),
    ("kai'fa · Japanese", "kai'fa · 学日语", "kai'fa · 日本語", "node"),
    ("Orange = new word · Click to commit", "橙色为生词 · 点击候选可上屏", "オレンジ＝未習語 · クリックで確定", "node"),

    # ---------- 02 featured tools ----------
    ("02 / FEATURED TOOLS", "02 / 实用工具", "02 / 実用ツール", "node"),
    ("Four everyday utilities crafted for real workflows",
     "四款每天都用得上的原生主力",
     "毎日のワークフローを支える 4 つのネイティブツール", "node"),
    (">Everyday tools, crafted to feel right<",
     ">把顺手的工具，<br>一件件打磨出来<",
     ">手に馴染む道具を、<br>ひとつずつ磨き上げる<", "raw"),
    ("From team agent workspaces, clean macOS archiving and fast multi-account email to encrypted Mac-to-iPhone LAN transfer — each built to solve real daily friction.",
     "从团队 Agent 协同、原生压缩解压、多账号桌面邮箱，到 Mac 与 iPhone 的加密局域网直传——每一件都为解决真实高频痛点而生。",
     "チームとエージェントの協働、クリーンな macOS 圧縮解凍、高速マルチアカウントメール、Mac〜iPhone 間の暗号化 LAN 直接転送まで。日々のリアルな課題を解決します。", "node"),
    ("→ Moving to org", "→ 即将迁入组织", "→ 組織へ移行予定", "node"),

    # Cortex
    ("A desktop workspace where teams work alongside AI agents. Ships as both an Electron desktop client and a Next.js web app from a single TypeScript monorepo so teammates and agents share one clean operational surface.",
     "面向团队与 AI Agent 并肩协作的桌面工作台。Electron 桌面客户端与 Next.js Web 端共享同一套 TypeScript monorepo 架构，让成员与多个 Agent 在统一工作区分配任务、审阅进度与同步上下文。",
     "チームが AI エージェントと並んで働くためのデスクトップワークスペース。Electron デスクトップ版と Next.js Web 版をひとつの TypeScript monorepo から提供し、タスク配分や進行確認を一元化します。", "node"),
    ("Electron desktop app and Next.js web app built from one monorepo",
     "Electron 桌面端与 Next.js Web 端同仓构建，体验一致",
     "Electron デスクトップと Next.js Web を単一 monorepo で一貫構築", "node"),
    ("Clean core / ui / views separation powered by React Query and Zustand",
     "分层核心架构（core / ui / views），React Query + Zustand 清晰解耦",
     "core / ui / views の明確な層分離（React Query + Zustand）", "node"),
    ("Designed around multi-agent team workflows across desktop and browser",
     "围绕多 Agent 团队协作流打磨，开箱支持桌面与浏览器双入口",
     "複数エージェントとのチーム協働ワークフローに最適化", "node"),
    ("View Cortex source", "查看 Cortex 源码", "Cortex のソースを見る", "node"),

    # Piesi
    ("Rust core · macOS + CLI", "Rust 核心 · macOS + CLI", "Rust コア · macOS + CLI", "node"),
    ("A modern native macOS archiver with a cross-platform Rust core: clean by default, zero garbled CJK filenames, and Finder-like archive browsing. Also ships a fast standalone CLI for Windows and Linux.",
     "默认干净、中文不乱码、能像 Finder 一样直接浏览压缩包的现代原生 Mac 压缩工具。采用跨平台 Rust 核心引擎，解决 Windows GBK 乱码与 __MACOSX 垃圾文件痛点，同时为 Windows / Linux 提供独立命令行版本。",
     "デフォルトでクリーン、中国語・日本語のファイル名も文字化けせず Finder 感覚で中身を閲覧できるモダンなネイティブ macOS 圧縮ツール。クロスプラットフォームの Rust コアを採用し、Windows / Linux 向け CLI も提供。", "node"),
    ("Automatic GBK encoding detection so Windows archives never garble",
     "自动识别 Windows GBK 中文文件名编码，彻底告别乱码",
     "Windows 作成アーカイブの GBK 文字コードを自動判別し文字化けを解消", "node"),
    ("Finder context menu and Quick Look spacebar preview without extracting",
     "Finder 右键菜单与空格 Quick Look 不解压预览压缩包目录树",
     "Finder 右クリックメニュー＆スペースキー Quick Look で解凍せず一覧プレビュー", "node"),
    ("Skips __MACOSX / .DS_Store clutter, supports AES-256 and multithreaded 7z / zip",
     "智能跳过 __MACOSX / .DS_Store，支持 AES-256 加密与多线程 7z / zip",
     "__MACOSX / .DS_Store を自動除外、AES-256 暗号化とマルチスレッド 7z / zip 対応", "node"),
    ("View Piesi on GitHub", "查看 Piesi 仓库", "Piesi のリポジトリを見る", "node"),
    ("Download CLI / Mac ↗", "下载 CLI / Mac 版 ↗", "CLI / Mac 版をダウンロード ↗", "node"),

    # MailFabrica
    ("A fast desktop email client built with Go and Wails v3 featuring Foxmail-style compact three-pane navigation. Handles many IMAP/SMTP accounts, theme-based grouping and full mail history — with an AI assistant, CLI and MCP built in.",
     "基于 Go 与 Wails v3 构建的高速桌面邮件客户端，致敬 Foxmail 的紧凑三栏高效布局。支持多账号 IMAP/SMTP、主题会话分组与往来邮件历史，并原生提供 AI 助手、命令行工具与 MCP 协议接入。",
     "Go と Wails v3 で構築した高速デスクトップメールクライアント。Foxmail 流のコンパクトな 3 ペイン構成で、複数 IMAP/SMTP アカウント、スレッド別グルーピング、送受信履歴に加え、AI アシスタント・CLI・MCP を標準搭載。", "node"),
    ("Presets for QQ, NetEase, Gmail, iCloud and enterprise mail with offline UID sync",
     "内置 QQ、网易、Gmail、iCloud 及企业邮箱预设，增量 UID 离线缓存",
     "QQ・NetEase・Gmail・iCloud・企業メールのプリセットとオフライン UID 同期", "node"),
    ("Unified inbox, unread &amp; invoice views, subject grouping and correspondence history",
     "统一收件箱 / 未读 / 发票视图，按主题归组与一键查看全部往来邮件",
     "統合受信箱・未読・請求書ビュー、件名グルーピングとやり取り履歴一覧", "node"),
    ("Built-in AI assistant, CLI and MCP server ready for your agent workflows",
     "原生配备 AI 助手、CLI 与 MCP 接口，可直接融入你的 Agent 工作流",
     "AI アシスタント・CLI・MCP サーバー内蔵でエージェント連携にも対応", "node"),
    ("Explore MailFabrica", "探索 MailFabrica", "MailFabrica を見る", "node"),
    ("Latest release ↗", "下载最新版本 ↗", "最新リリースをダウンロード ↗", "node"),

    # Tandem
    ("macOS + iOS · Local LAN", "macOS + iOS · 局域网直传", "macOS + iOS · ローカル LAN", "node"),
    ("Clipboard, screenshot and screen recording bridge between Mac and iPhone. Send text, links, code snippets, screenshots and files straight to your phone over encrypted local LAN — no accounts, no cloud servers.",
     "面向 Mac 与 iPhone 的剪贴板、截图与录屏工具。把 Mac 上的文字、链接、代码片段、截图与文件通过加密局域网直达 iPhone，不经过任何云端服务器，也无需注册账号。",
     "Mac と iPhone をつなぐクリップボード・スクリーンショット・画面収録ツール。テキストやコード、スクショ、ファイルを暗号化ローカル LAN 経由で直接 iPhone へ送信。アカウント不要、クラウド経由なし。", "node"),
    ("Encrypted peer-to-peer LAN sync sends clipboard and files in milliseconds",
     "端到端加密局域网点对点直传，剪贴板与文件毫秒同步到手机",
     "エンドツーエンド暗号化 LAN 直接転送でクリップボードやファイルを瞬時に同期", "node"),
    ("All-in-one screenshot, OCR text extraction, screen recording and quick markup",
     "一站式集成截图、文字 OCR 识别、高清录屏与图片快速标注编辑",
     "スクリーンショット、OCR 文字抽出、画面収録、素早い注釈編集を一体化", "node"),
    ("Zero accounts, zero cloud relays — everything stays between your own devices",
     "无账号、无云端中转、无隐私上传，数据始终只在你的设备之间流动",
     "アカウント不要・クラウド中継なし。データは常にあなたの端末間だけで完結", "node"),
    ("Explore Tandem", "了解 Tandem", "Tandem を見る", "node"),

    # ---------- 03 matrix ----------
    ("03 / ALL REPOS", "03 / 全部仓库", "03 / 全リポジトリ", "node"),
    ("Browse GitHub org ↗", "查看全部仓库 ↗", "GitHub で全部見る ↗", "node"),
    (">Workshop index<", ">工坊全量索引<", ">工房インデックス<", "raw"),
    ("Filter every open-source project under OpenFabrica, personal repos moving into the org, and early-stage builds taking shape in public.",
     "按平台与技术方向快速筛选 OpenFabrica 组织下的全部开源项目、即将迁入的个人仓库与早期探索。",
     "OpenFabrica の全オープンソースプロジェクト、移行予定の個人リポジトリ、初期段階の試作をカテゴリ別に探せます。", "node"),
    ("All", "全部", "すべて", "node"),
    ("macOS Native", "macOS 原生", "macOS ネイティブ", "node"),
    ("Rust &amp; Cross-Platform", "Rust 与跨平台", "Rust・クロスプラットフォーム", "node"),
    ("AI Workflows", "AI 协作", "AI ワークフロー", "node"),
    ("10 open-source repos", "共 10 个开源项目", "全 10 リポジトリ", "node"),
    ("01 / TERMINAL", "01 / 终端工作区", "01 / ターミナル", "node"),
    ("02 / INPUT METHOD", "02 / 跨平台输入法", "02 / 入力メソッド", "node"),
    ("03 / EMAIL CLIENT", "03 / 邮件客户端", "03 / メールクライアント", "node"),
    ("04 / ARCHIVER", "04 / 压缩解压", "04 / 圧縮・解凍", "node"),
    ("05 / TEAM AGENT", "05 / 团队协作台", "05 / チーム連携", "node"),
    ("06 / LAN BRIDGE", "06 / 跨端直传", "06 / LAN 連携", "node"),
    ("07 / LOCAL TO-DO", "07 / 本地待办", "07 / ローカル ToDo", "node"),
    ("08 / DISK CLEANUP", "08 / 磁盘清理", "08 / ディスク整理", "node"),
    ("09 / SPREADSHEET", "09 / 电子表格", "09 / 表計算", "node"),
    ("10 / WORD PROCESSOR", "10 / 文字处理", "10 / 文書作成", "node"),
    ("Native macOS workspace combining terminals, files and previews. Pure AppKit + Ghostty engine with recursive splits, SSH and agent tracking.",
     "原生 macOS 工作区，终端、文件与预览同窗集成。纯 AppKit + Ghostty 引擎，支持递归分屏、SSH 与 Claude Code / Codex 会话追踪。",
     "ターミナル・ファイル・プレビューをひとつに統合したネイティブ macOS ワークスペース。純 AppKit + Ghostty エンジン。", "node"),
    ("Cross-platform pinyin and Wubi IME in Rust. Local-model sentence reranking with inline language-learning glosses, zero uploads.",
     "Rust 编写的跨平台拼音与五笔输入法。停手 0.1 秒整句纠错重排，候选旁附带外语释义，零上传免账号。",
     "Rust 製のクロスプラットフォーム入力メソッド。ローカルモデルによる文単位並べ替えと学習言語の訳表示。データ送信なし。", "node"),
    ("Fast desktop email client in Go and Wails v3. Compact three-pane layout, multi-account IMAP/SMTP, AI assistant, CLI and MCP.",
     "Go + Wails v3 打造的高速桌面邮件客户端，Foxmail 式紧凑三栏布局，支持多账号、AI 助手、CLI 与 MCP。",
     "Go + Wails v3 製の高速デスクトップメールクライアント。コンパクトな 3 ペイン、マルチアカウント、AI・CLI・MCP 対応。", "node"),
    ("Clean native macOS archiver with a Rust core. Auto GBK detection, Finder Quick Look previews, and cross-platform CLI.",
     "默认干净、GBK 中文不乱码、支持 Quick Look 的现代原生 Mac 压缩工具，Rust 核心并提供跨平台 CLI。",
     "クリーンで文字化けしないネイティブ macOS 圧縮ツール。Rust コア、Quick Look プレビュー、クロスプラットフォーム CLI 搭載。", "node"),
    ("Desktop workspace where teams work alongside AI agents. Electron desktop app and Next.js web app from one TypeScript monorepo.",
     "团队与 AI Agent 协同工作的桌面工作台。Electron 桌面端与 Next.js Web 端出自同一个 TypeScript monorepo。",
     "チームと AI エージェントが協働するデスクトップワークスペース。Electron と Next.js を単一 TypeScript monorepo で提供。", "node"),
    ("Mac and iPhone clipboard, screenshot, OCR and screen recording tool over encrypted local LAN. No accounts, no cloud.",
     "Mac 与 iPhone 剪贴板、截图与录屏工具，加密局域网直传，内置 OCR 与标注，无账号无云端。",
     "Mac と iPhone を暗号化ローカル LAN で結ぶクリップボード・スクショ・OCR・画面収録ツール。アカウント・クラウド不要。", "node"),
    ("Local-only to-do app for macOS in pure AppKit. Areas, projects, quick entry and direct import from Things 3.",
     "纯 AppKit 构建的 macOS 本地待办应用。支持区域、项目与快速录入，可直接从 Things 3 导入已有任务。",
     "純 AppKit 製のローカル専用 macOS ToDo アプリ。エリア、プロジェクト、クイック入力、Things 3 からの取り込みに対応。", "node"),
    ("Find what is eating your Mac disk — caches, Xcode leftovers and forgotten downloads — and inspect every item before deleting.",
     "macOS 磁盘清理工具，找出缓存、Xcode 残留与遗忘下载；删除前先清晰列出全部内容，安全可控。",
     "Mac のディスクを圧迫するキャッシュや Xcode 残骸、放置ファイルを検出し、削除前に一覧確認して安全に片づけます。", "node"),
    ("Pure Rust spreadsheet engine and app designed to run smoothly on both desktop and web, evolving in the open on GitHub.",
     "纯 Rust 打造的电子表格引擎与应用，桌面端与网页端都能流畅运行，在 GitHub 公开演进。",
     "デスクトップでも Web でも軽快に動く純 Rust 製の表計算エンジン＆アプリ。GitHub で公開開発中。", "node"),
    ("Lightweight local word processor written in pure Rust with native .docx reading and writing, taking shape in public.",
     "纯 Rust 编写的轻量本地文字处理软件，原生读写 .docx 文档，持续公开打磨中。",
     "純 Rust 製の軽量ローカル文書作成アプリ。.docx のネイティブ読み書きに対応し、公開しながら開発中。", "node"),
    ("Rust Core", "Rust 核心", "Rust コア", "node"),
    ("Desktop + Web", "桌面 + Web", "デスクトップ + Web", "node"),
    ("Encrypted LAN", "局域网直传", "暗号化 LAN", "node"),
    ("Local utility", "本地工具", "ローカルツール", "node"),
    ("Early stage", "早期阶段", "初期段階", "node"),
    ("Every repository ships with public source, clear licensing and active commits.",
     "每个项目均有公开源码、协议说明与持续提交记录。",
     "すべてのリポジトリにソースコード・ライセンス・継続的なコミットを公開しています。", "node"),

    # ---------- 04 principles ----------
    ("04 / PRINCIPLES", "04 / 工坊理念", "04 / 理念", "node"),
    ("How things get made here", "我们怎么在这里做东西", "ここでのものづくり", "node"),
    (">Ship sharp tools. Keep clear principles<",
     ">做成好工具。<br>也守住原则<",
     ">良い道具をつくり、<br>原則を守り抜く<", "raw"),
    ("Hover or click any principle to inspect the four non-negotiables behind OpenFabrica: native craft, local privacy, open source and agent collaboration.",
     "悬停或点击右侧任意条目，查看 OpenFabrica 在原生架构、本地隐私、默认开源与 AI 协作上的四条底线。",
     "右の項目にホバーまたはクリックすると、ネイティブ優先・ローカル優先・オープン・エージェント協働の 4 つの原則を確認できます。", "node"),
    ("Apps that feel at home on your machine, not a browser in disguise.",
     "应用就该像本地应用，而不是套了壳的浏览器。",
     "ブラウザの仮装ではなく、マシンになじむネイティブアプリを。", "node"),
    ("Native first", "原生优先", "ネイティブ優先", "node"),
    ("AppKit on the Mac, Rust and Go where it counts. Apps that feel at home on your machine, not a browser in disguise.",
     "Mac 上用 AppKit，关键处用 Rust 与 Go。应用就该像本地应用，而不是套了壳的浏览器。",
     "Mac では AppKit、要所では Rust と Go。ブラウザの仮装ではなく、マシンになじむアプリを。", "node"),
    ("Local first", "本地优先", "ローカルファースト", "node"),
    ("Your data stays on your disk. No forced accounts, no silent uploads — cloud features are opt-in.",
     "数据留在你自己的硬盘上。不强制注册，不偷偷上传，云功能都由你决定是否开启。",
     "データはあなたのディスクに。アカウントの強制も、勝手なアップロードもありません。クラウド機能はオプトインです。", "node"),
    ("Open by default", "默认开源", "デフォルトでオープン", "node"),
    ("Source, issues and roadmaps live on GitHub. Fork it, fix it, ship your own version.",
     "源码、Issue 和路线图都在 GitHub 上。欢迎 Fork、修改，发布你自己的版本。",
     "ソース、Issue、ロードマップは GitHub に。フォークして、直して、自分の版を出してください。", "node"),
    ("Built with agents", "与 AI Agent 协作", "エージェントと共につくる", "node"),
    ("A small crew working alongside AI coding agents, out in the open — agent instructions ship right in the repo.",
     "与 AI 编程 Agent 并肩打磨每一行代码，过程全部公开，Agent 指令文件直接随仓库发布。",
     "AI コーディングエージェントと肩を並べて開発。すべてオープンに、エージェント向け指示ファイルもリポジトリに同梱しています。", "node"),
    ("Browse all source code &amp; AGENTS.md on GitHub",
     "在 GitHub 浏览全部项目源码与 AGENTS.md",
     "GitHub で全ソースコードと AGENTS.md を見る", "node"),

    # ---------- 05 FAQ (visible + JSON-LD) ----------
    ("05 / FAQ", "05 / 常见问题", "05 / よくある質問", "node"),
    ("Projects, platforms, licenses and contributing",
     "项目定位、平台支持与开源协议",
     "プロジェクト・対応環境・ライセンス・貢献方法", "node"),
    (">Questions, answered<", ">常见问答<", ">よくある質問<", "raw"),
    ("Everything you need to know about OpenFabrica. Have another question? Open an issue on GitHub anytime.",
     "关于 OpenFabrica 的一切基础说明，有更多想法欢迎直接在 GitHub 开 Issue 讨论。",
     "OpenFabrica についての基本情報です。ほかに気になる点があれば GitHub の Issue で気軽にどうぞ。", "node"),
    ("Expand all", "展开全部", "すべて開く", "node"),
    ("What is OpenFabrica?", "OpenFabrica 是什么？", "OpenFabrica とは？", "raw"),
    ("OpenFabrica is an open-source GitHub organization (github.com/OpenFabrica) that builds native desktop apps, developer tools and local-first software for makers, builders and creatives. Its projects include Aster, Glimmer, Cortex, Piesi, MailFabrica, Tandem, Shishi, Tidy, gridfabrica and wordfabrica.",
     "OpenFabrica 是一个开源 GitHub 组织（github.com/OpenFabrica），为创客、开发者和创作者打造原生桌面应用、开发者工具和本地优先软件。项目包括 Aster、Glimmer 微明、Cortex、Piesi、MailFabrica、Tandem、拾事 Shishi、Tidy、gridfabrica 与 wordfabrica。",
     "OpenFabrica は、メイカー・開発者・クリエイターのためにネイティブデスクトップアプリ、開発者ツール、ローカルファーストなソフトウェアをつくるオープンソースの GitHub オーガニゼーション（github.com/OpenFabrica）です。Aster、Glimmer、Cortex、Piesi、MailFabrica、Tandem、Shishi（拾事）、Tidy、gridfabrica、wordfabrica などのプロジェクトがあります。", "raw"),
    ("What is Aster?", "Aster 是什么？", "Aster とは？", "raw"),
    ("Aster is a native macOS terminal workspace written in Swift and AppKit and powered by the Ghostty terminal engine. It combines terminals, a file browser, an editor and previews in one window, with tabs, recursive splits, SSH workspaces and status tracking for Claude Code and Codex sessions. It is MIT-licensed and needs macOS 14 or later.",
     "Aster 是用 Swift 和 AppKit 编写、基于 Ghostty 终端引擎的原生 macOS 终端工作区。它把终端、文件浏览器、编辑器和预览放在同一个窗口里，支持标签页、递归分屏、SSH 工作区，并能追踪 Claude Code 和 Codex 会话状态。采用 MIT 协议，需要 macOS 14 及以上版本。",
     "Aster は Swift と AppKit で書かれ、Ghostty ターミナルエンジンで動くネイティブ macOS ターミナルワークスペースです。ターミナル、ファイルブラウザ、エディタ、プレビューをひとつのウィンドウにまとめ、タブ、再帰的な分割、SSH ワークスペース、Claude Code / Codex セッションのステータス表示に対応しています。MIT ライセンスで、macOS 14 以降が必要です。", "raw"),
    ("What is Glimmer?", "Glimmer 微明是什么？", "Glimmer（微明）とは？", "raw"),
    ("Glimmer (微明) is a cross-platform input method written in Rust, derived from Qingjian. You can type a whole sentence of pinyin while a local model reranks candidates, and see a short translation in the language you are learning. It runs on macOS, Windows and Linux, uploads nothing, and is licensed GPL-3.0-or-later.",
     "Glimmer 微明是用 Rust 编写的跨平台输入法，源自青简。可以整句输入拼音，由本地模型对候选词重新排序，并在候选旁显示你正在学习的语言的简短释义。支持 macOS、Windows 和 Linux，不上传任何数据，采用 GPL-3.0-or-later 协议。",
     "Glimmer（微明）は Rust で書かれたクロスプラットフォームの中国語入力メソッドで、青簡（Qingjian）から派生しました。ピンインを文単位で入力するとローカルモデルが候補を並べ替え、学習中の言語での短い訳も表示します。macOS・Windows・Linux に対応し、データは一切アップロードしません。ライセンスは GPL-3.0-or-later です。", "raw"),
    ("Which platforms do the projects support?", "这些项目支持哪些平台？", "対応プラットフォームは？", "raw"),
    ("Aster, Piesi, Shishi and Tidy target macOS (Piesi also ships a CLI for Windows and Linux). Tandem connects macOS and iOS over local LAN. Glimmer, MailFabrica, gridfabrica and wordfabrica target cross-platform desktop, and Cortex ships as both an Electron desktop app and a Next.js web app.",
     "Aster、Piesi、拾事和 Tidy 是 macOS 应用（Piesi 同时提供 Windows / Linux CLI）。Tandem 通过加密局域网连接 macOS 与 iOS。Glimmer、MailFabrica、gridfabrica 和 wordfabrica 支持跨平台桌面端，Cortex 同时提供 Electron 桌面端和 Next.js Web 端。",
     "Aster・Piesi・Shishi・Tidy は macOS 対応（Piesi は Windows / Linux 向け CLI も提供）。Tandem は macOS と iOS をローカル LAN で接続。Glimmer・MailFabrica・gridfabrica・wordfabrica はクロスプラットフォーム、Cortex は Electron と Next.js Web の両方を提供します。", "raw"),
    ("Is the code free to use?", "代码可以免费使用吗？", "コードは無料で使えますか？", "raw"),
    ("All source code is public on GitHub. Each project carries its own license: Aster is MIT, Piesi is MIT / Apache-2.0, and Glimmer is GPL-3.0-or-later. Check the LICENSE file in each repository for details.",
     "所有源码都公开在 GitHub 上。每个项目有各自的开源协议：Aster 为 MIT，Piesi 为 MIT / Apache-2.0，Glimmer 为 GPL-3.0-or-later。具体请查看各仓库的 LICENSE 文件。",
     "ソースコードはすべて GitHub で公開しています。ライセンスは各プロジェクトで異なり、Aster は MIT、Piesi は MIT / Apache-2.0、Glimmer は GPL-3.0-or-later です。詳しくは各リポジトリの LICENSE をご確認ください。", "raw"),
    ("How can I contribute?", "如何参与贡献？", "どうやって貢献できますか？", "raw"),
    ("Star a repository, open an issue or send a pull request on GitHub. Contributions of every size are welcome, from typo fixes to new features.",
     "在 GitHub 上点 Star、提 Issue 或发 Pull Request 都可以。从修正错别字到新功能，任何大小的贡献都欢迎。",
     "GitHub でリポジトリに Star をつける、Issue を立てる、プルリクエストを送る、どれも歓迎です。誤字の修正から新機能まで、どんな大きさの貢献でも大歓迎です。", "raw"),
    ("Who maintains OpenFabrica?", "谁在维护 OpenFabrica？", "誰が運営していますか？", "raw"),
    ("OpenFabrica was started by Z.He (@daveylan2 on X, rambocode on GitHub), an engineer who writes about AI developer tools, vibe coding and open source at AI SOP Lab.",
     "OpenFabrica 由 Z.He 发起（X：@daveylan2，GitHub：rambocode）。他是一名工程师，在 AI SOP Lab 分享 AI 开发工具、Vibe Coding 和开源相关内容。",
     "OpenFabrica は Z.He（X：@daveylan2、GitHub：rambocode）がはじめました。AI SOP Lab で AI 開発ツール、バイブコーディング、オープンソースについて発信しているエンジニアです。", "raw"),

    # ---------- 06 about / org / footer / cmdk ----------
    ("06 / MAKER &amp; JOIN IN", "06 / 关于与参与", "06 / つくり手・参加する", "node"),
    ("Pull up a stool. The workshop is open.", "搬个凳子坐下，工坊开门了", "椅子を引いて、どうぞ。工房は開いています。", "node"),
    ("A great everyday tool deserves to be crafted natively.",
     "一个顺手的工具，值得用原生代码亲手打磨。",
     "毎日手にする道具だからこそ、ネイティブで丁寧に仕上げる。", "node"),
    ("I'm Z.He — engineer, tinkerer and founder of OpenFabrica. I write about AI developer tools, vibe coding and open source at AI SOP Lab.",
     "我是 Z.He，工程师、爱折腾的创造者，OpenFabrica 开源工坊的发起人。平时在 AI SOP Lab 分享 AI 开发工具、Vibe Coding 与开源实践。",
     "エンジニアでいじり好きの Z.He です。OpenFabrica をはじめ、AI SOP Lab で AI 開発ツールやバイブコーディング、オープンソースについて発信しています。", "node"),
    ("This workshop holds both shipped apps and the open trail of building software alongside AI coding agents. Try a release, open an issue, or fork a repo and take it further.",
     "这里放的不只是成品应用，也是和 AI Agent 并肩造软件的公开现场。欢迎下载试用、提 Issue，或者直接 Fork 接着做。",
     "ここにあるのは完成したアプリだけでなく、AI エージェントとソフトをつくる公開の記録でもあります。リリースを試したり、Issue を立てたり、フォークして先へ進めてみてください。", "node"),
    ("AI SOP Lab · Dev tools &amp; open source", "AI SOP Lab · 开发日常与开源", "AI SOP Lab · 開発ツールと OSS", "node"),
    ("Personal repos &amp; daily commits", "个人仓库与持续提交", "個人リポジトリと日々のコミット", "node"),
    ("Star a repo, open an issue or send a pull request — every contribution counts.",
     "点个 Star、提个 Issue、发个 Pull Request，再小的贡献也欢迎。",
     "Star、Issue、プルリクエスト。どんな大きさの貢献も歓迎です。", "node"),
    ("Tools for makers, crafted in the open.<br>Native first, local first, open by default.",
     "为创造者打造的开源软件工坊。<br>原生优先，本地优先，每一行代码公开。",
     "つくる人のためのオープンソース工房。<br>ネイティブ優先、ローカル優先、デフォルトでオープン。", "raw"),
    ("GitHub Organization", "GitHub 开源组织", "GitHub オーガニゼーション", "node"),
    ("Start with the flagship", "从旗舰开始体验", "フラッグシップから試す", "node"),
    ("Try Aster", "试试 Aster", "Aster を試す", "node"),
    ("More from the workshop", "工坊里的探索项目", "工房のそのほかのプロジェクト", "node"),
    ("Archiver ↗", "原生压缩 ↗", "圧縮ツール ↗", "node"),
    ("LAN Bridge ↗", "局域网直传 ↗", "LAN 連携 ↗", "node"),
    ("Rust Grid ↗", "Rust 表格 ↗", "Rust 表計算 ↗", "node"),
    ("Rust Docs ↗", "Rust 文档 ↗", "Rust 文書 ↗", "node"),
    ("© 2026 OpenFabrica · Tools for makers, crafted in the open",
     "© 2026 OpenFabrica · 为创造者造工具，每一行都公开",
     "© 2026 OpenFabrica · つくる人のための道具を、オープンに", "node"),
    ("Back to top ↑", "回到顶部 ↑", "トップへ戻る ↑", "node"),

    # cmdk
    ('placeholder="Search tools (Aster / Glimmer / Cortex / Piesi / MailFabrica / Tandem)…"',
     'placeholder="搜索项目（Aster / Glimmer / Cortex / Piesi / MailFabrica / Tandem）…"',
     'placeholder="プロジェクトを検索（Aster / Glimmer / Cortex / Piesi / MailFabrica / Tandem）…"', "raw"),
    ("FLAGSHIPS &amp; FEATURED TOOLS", "旗舰与实用工具", "フラッグシップ＆実用ツール", "node"),
    ("Aster — Native macOS terminal workspace", "Aster — 原生 macOS 终端工作区", "Aster — ネイティブ macOS ターミナルワークスペース", "node"),
    ("Glimmer 微明 — Cross-platform local-first IME", "Glimmer 微明 — 跨平台本地重排输入法", "Glimmer 微明 — クロスプラットフォーム入力メソッド", "node"),
    ("Cortex — Team &amp; AI agent desktop workspace", "Cortex — 团队与 AI Agent 协同工作台", "Cortex — チーム＆AI エージェント作業環境", "node"),
    ("Piesi — Modern native macOS archiver", "Piesi — 现代原生 Mac 压缩 / 解压工具", "Piesi — モダンなネイティブ macOS 圧縮ツール", "node"),
    ("MailFabrica — Go + Wails desktop email client", "MailFabrica — Go + Wails 桌面邮件客户端", "MailFabrica — Go + Wails メールクライアント", "node"),
    ("Tandem — Mac ↔ iPhone encrypted LAN bridge", "Tandem — Mac ↔ iPhone 加密局域网直传与截录屏", "Tandem — Mac ↔ iPhone 暗号化 LAN 連携", "node"),
    ("QUICK NAVIGATION", "站内快速导航", "クイックナビゲーション", "node"),
    ("Jump to · 02 Featured tools", "跳转到 · 02 实用工具展陈", "02 実用ツールへ移動", "node"),
    ("Jump to · 03 All repos index (10)", "跳转到 · 03 全部仓库索引（10 个项目）", "03 全リポジトリ索引へ移動（10 件）", "node"),
    ("Skills Guide — pstack-guide ↗", "Skill 整理 — pstack-guide ↗", "Skill まとめ — pstack-guide ↗", "node"),
    ("External ↗", "外部链接 ↗", "外部リンク ↗", "node"),
    ("Press ESC to close · Click any item", "按 ESC 关闭 · 点击条目直达", "ESC で閉じる · クリックで移動", "node"),
]


def stamp_assets(html: str) -> str:
    def add_fingerprint(match: re.Match) -> str:
        fingerprint = sha256((ROOT / "public" / match["path"]).read_bytes()).hexdigest()[:10]
        return f'{match["attribute"]}="/{match["path"]}?v={fingerprint}"'

    return re.sub(r'(?P<attribute>href|src)="/(?P<path>[\w./-]+\.(?:css|js|jpg))"', add_fingerprint, html)


def build(code: str) -> str:
    cfg = LANGS[code]
    s = TEMPLATE
    url = BASE + cfg["path"]
    s = s.replace('<html lang="en">', f'<html lang="{cfg["html"]}">', 1)
    s = s.replace('<link rel="canonical" href="https://openfabrica.dev/">', f'<link rel="canonical" href="{url}">', 1)
    s = s.replace('<meta property="og:url" content="https://openfabrica.dev/">', f'<meta property="og:url" content="{url}">', 1)
    s = s.replace('content="en_US">', f'content="{cfg["og_locale"]}">', 1)
    s = s.replace('https://openfabrica.dev/og.png', BASE + cfg["og"])
    s = s.replace(f'data-l="{code}">', f'data-l="{code}" aria-current="page">', 1)
    if code == "en":
        return s
    idx = 1 if code == "zh" else 2
    for row in T:
        en, tr, mode = row[0], row[idx], row[3]
        old, new = (f">{en}<", f">{tr}<") if mode == "node" else (en, tr)
        if old not in s:
            raise SystemExit(f"[{code}] not found in template: {old[:90]!r}")
        s = s.replace(old, new)
    return s


if __name__ == "__main__":
    for code, cfg in LANGS.items():
        home_html = build(code)
        pages = {
            ROOT / cfg["out"]: home_html,
            ROOT / "public" / games_path(cfg["path"]).strip("/") / "index.html": render_games_page(code, home_html, LANGS),
        }
        for out, html in pages.items():
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(stamp_assets(html), encoding="utf-8")
            print("wrote", out.relative_to(ROOT))
