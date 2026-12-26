import json
import re
from collections import Counter
from dataclasses import dataclass

BASE = "https://openfabrica.dev"


@dataclass(frozen=True)
class Game:
    slug: str
    category: str
    name_and_tagline: dict[str, tuple[str, str]]

    @property
    def path(self) -> str:
        return f"/games/{self.slug}/"


GAMES = [
    Game("last-sound", "puzzle", {
        "en": ("The Last Sound", "Pitch dark. Sound lights your way, and draws the monsters."),
        "zh": ("最后一个声音", "出声才能看见路，也会引来怪物。"),
        "ja": ("最後の音", "音を出すと道が見える。でも怪物も寄ってくる。"),
    }),
    Game("time-gardener", "puzzle", {
        "en": ("Time Gardener", "Turn the clock, grow trees into bridges, and bring the little fox home."),
        "zh": ("时间园丁", "拨动时钟，让树长成桥，送小狐狸回家。"),
        "ja": ("時間の庭師", "時計を回して木を橋に育て、子ぎつねを家へ帰そう。"),
    }),
    Game("shadow-architect", "puzzle", {
        "en": ("Shadow Architect", "Move the blocks and the lamp. Build a path out of shadows."),
        "zh": ("影子建筑师", "摆积木和灯，用影子给小人搭路。"),
        "ja": ("影の建築家", "積み木とランプを動かして、影で道をつくろう。"),
    }),
    Game("close-the-popups", "minute", {
        "en": ("Close the Popups", "60 seconds. Close as many as you can."),
        "zh": ("关掉弹窗", "60 秒，关得越多越好。"),
        "ja": ("ポップアップを閉じろ", "60 秒でいくつ閉じられる？"),
    }),
    Game("park-in-the-dark", "minute", {
        "en": ("Park in the Dark", "No headlights, pitch-black garage. Hit the wall and you pay."),
        "zh": ("摸黑停车", "车灯坏了，车库全黑。撞墙你赔。"),
        "ja": ("まっくら駐車", "ライト故障、車庫は真っ暗。ぶつけたら自腹。"),
    }),
    Game("slack-off-master", "minute", {
        "en": ("Slack-Off Master", "Hold to slack off. Let go before the boss turns around."),
        "zh": ("摸鱼大师", "按住屏幕摸鱼，老板回头前松手。"),
        "ja": ("サボりの達人", "長押しでサボる。上司が振り向く前に離す。"),
    }),
    Game("odd-color-out", "minute", {
        "en": ("Odd Color Out", "One tile is a different color. One wrong tap ends it."),
        "zh": ("哪块颜色不对", "有一块颜色不一样，点错就结束。"),
        "ja": ("ちがう色はどれ", "1 枚だけ色がちがう。まちがえたら終わり。"),
    }),
    Game("cut-in-half", "minute", {
        "en": ("Cut in Half", "A strange new shape every day. One cut, two equal halves."),
        "zh": ("一刀两半", "每天一个怪形状，一刀切成两半。"),
        "ja": ("まっぷたつ", "毎日ひとつの変な形を、一太刀で半分に。"),
    }),
    Game("monster-eats-numbers", "kids", {
        "en": ("Monster Eats Numbers", "Feed the monster numbers that add up."),
        "zh": ("怪兽吃数字", "喂对数字，凑出怪兽想吃的数。"),
        "ja": ("すうじモンスター", "数字を食べさせて、ぴったりの数にしよう。"),
    }),
    Game("robot-go-home", "kids", {
        "en": ("Robot Go Home", "Line up the arrows and bring the robot home."),
        "zh": ("小机器人回家", "排好箭头，送机器人回家。"),
        "ja": ("ロボットおうちへ", "矢印をならべて、ロボットをおうちへ。"),
    }),
    Game("draw-to-save-chick", "kids", {
        "en": ("Save the Chick", "Draw a line to stop the falling rocks."),
        "zh": ("画线救小鸡", "画一条线，挡住滚下来的石头。"),
        "ja": ("ひよこをまもれ", "線をかいて、転がる石をふせごう。"),
    }),
    Game("pizza-shop", "kids", {
        "en": ("Pizza Shop", "Cut the right slices, add the right toppings."),
        "zh": ("披萨小店", "切对份数，放对配料。"),
        "ja": ("ピザやさん", "注文どおりに切って、具をのせよう。"),
    }),
    Game("shadow-detective", "kids", {
        "en": ("Shadow Detective", "Turn the blocks until the shadow matches."),
        "zh": ("影子侦探", "转动积木，拼出一样的影子。"),
        "ja": ("かげたんてい", "つみきを回して、同じかげをつくろう。"),
    }),
]

EAGER_IMAGE_COUNT = 4

PAGE_TEXT = {
    "en": {
        "title": "Games — OpenFabrica",
        "heading": "Play a round",
        "lead": "Free browser games. No download, no sign-up. In-game text is in Chinese.",
        "all": "All",
        "puzzle": "Puzzles",
        "minute": "One minute a round",
        "kids": "Ages 6–10",
        "filters": "Filter games",
        "pagination": "Pages",
        "previous": "Previous",
        "next": "Next",
    },
    "zh": {
        "title": "网页小游戏 — OpenFabrica",
        "heading": "来一局",
        "lead": "免费网页小游戏，打开就能玩，不用下载，不用登录。",
        "all": "全部",
        "puzzle": "解谜",
        "minute": "一分钟一局",
        "kids": "6–10 岁",
        "filters": "筛选游戏",
        "pagination": "分页",
        "previous": "上一页",
        "next": "下一页",
    },
    "ja": {
        "title": "ブラウザゲーム — OpenFabrica",
        "heading": "ひと勝負",
        "lead": "無料のブラウザゲーム。ダウンロードも登録も不要。ゲーム内の文字は中国語です。",
        "all": "すべて",
        "puzzle": "パズル",
        "minute": "1 分でひと勝負",
        "kids": "6〜10 歳",
        "filters": "ゲームを絞り込む",
        "pagination": "ページ",
        "previous": "前へ",
        "next": "次へ",
    },
}


def games_path(home_path: str) -> str:
    return f"{home_path}games/"


def element(home_html: str, tag: str, css_class: str) -> str:
    match = re.search(rf'<{tag} class="{css_class}"[^>]*>.*?</{tag}>', home_html, re.S)
    if match is None:
        raise SystemExit(f"<{tag} class={css_class!r}> not found in the home page")
    return match.group(0)


def adapt_header(home_html: str, home_path: str, langs: dict) -> str:
    header = element(home_html, "header", "site-header")
    header = header.replace('href="#top"', f'href="{home_path}"').replace('href="#', f'href="{home_path}#')
    for cfg in langs.values():
        header = header.replace(f'href="{cfg["path"]}" hreflang', f'href="{games_path(cfg["path"])}" hreflang')
    own_link = f'href="{games_path(home_path)}">'
    if own_link not in header:
        raise SystemExit("games link not found in the site header")
    return header.replace(own_link, f'{own_link[:-1]} aria-current="page">', 1)


def render_card(position: int, game: Game, code: str) -> str:
    name, tagline = game.name_and_tagline[code]
    loading = "eager" if position < EAGER_IMAGE_COUNT else "lazy"
    return f"""          <li data-category="{game.category}"><a class="game-card" href="{game.path}">
            <img src="/images/games/{game.slug}.jpg" width="600" height="800" alt="" loading="{loading}">
            <h2>{name}</h2>
            <p>{tagline}</p>
          </a></li>"""


def render_filter(category: str, count: int, code: str) -> str:
    is_pressed = "true" if category == "all" else "false"
    return (
        f'          <button class="filter-btn" type="button" data-category-filter="{category}" aria-pressed="{is_pressed}">'
        f"<span>{PAGE_TEXT[code][category]}</span> <small>{count}</small></button>"
    )


def structured_data(code: str, url: str) -> str:
    items = [
        {
            "@type": "ListItem",
            "position": position,
            "item": {
                "@type": "VideoGame",
                "name": game.name_and_tagline[code][0],
                "description": game.name_and_tagline[code][1],
                "url": BASE + game.path,
                "image": f"{BASE}/images/games/{game.slug}.jpg",
                "gamePlatform": "Web browser",
                "inLanguage": "zh-CN",
            },
        }
        for position, game in enumerate(GAMES, start=1)
    ]
    page = {"@context": "https://schema.org", "@type": "ItemList", "url": url, "itemListElement": items}
    return json.dumps(page, ensure_ascii=False, indent=2)


def render_games_page(code: str, home_html: str, langs: dict) -> str:
    cfg, text = langs[code], PAGE_TEXT[code]
    url = BASE + games_path(cfg["path"])
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{hreflang}" href="{BASE}{games_path(path)}">'
        for hreflang, path in [*((lang["html"], lang["path"]) for lang in langs.values()), ("x-default", "/")]
    )
    counts = {"all": len(GAMES), **Counter(game.category for game in GAMES)}
    filters = "\n".join(render_filter(category, count, code) for category, count in counts.items())
    cards = "\n".join(render_card(position, game, code) for position, game in enumerate(GAMES))
    footer = re.sub(r'href="#(?!top")', f'href="{cfg["path"]}#', element(home_html, "footer", "site-footer"))
    return f"""<!doctype html>
<html lang="{cfg["html"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{text["title"]}</title>
<meta name="description" content="{text["lead"]}">
<link rel="canonical" href="{url}">
{alternates}
<meta name="theme-color" content="#0b0c10">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="website">
<meta property="og:site_name" content="OpenFabrica">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{text["title"]}">
<meta property="og:description" content="{text["lead"]}">
<meta property="og:image" content="{BASE}/images/games/index-og-{code}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{cfg["og_locale"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:creator" content="@daveylan2">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/Geist-Variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css">
<script type="application/ld+json">
{structured_data(code, url)}
</script>
</head>
<body id="top">
  {element(home_html, "a", "skip")}

  {adapt_header(home_html, cfg["path"], langs)}

  <main id="main">
    <section class="games-section">
      <div class="wrap">
        <h1>{text["heading"]}<span class="accent">.</span></h1>
        <p class="games-lead">{text["lead"]}</p>
        <div id="game-filters" class="filter-tabs" role="group" aria-label="{text["filters"]}">
{filters}
        </div>
        <ul id="game-catalog" class="game-shelf">
{cards}
        </ul>
        <nav id="game-pagination" class="game-pagination" aria-label="{text["pagination"]}" data-previous-label="{text["previous"]}" data-next-label="{text["next"]}" hidden></nav>
      </div>
    </section>
  </main>

  {footer}

  <script src="/games-catalog.js"></script>
</body>
</html>
"""
