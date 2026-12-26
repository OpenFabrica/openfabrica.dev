#!/usr/bin/env python3
"""Build every game in ../games and copy the output to public/games/<slug>/.

Usage:  python3 sync_games.py [slug ...]
"""
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from html import escape
from pathlib import Path

from games import BASE, GAMES, Game

ROOT = Path(__file__).parent
SOURCE = ROOT.parent / "games"
SOCIAL_META = re.compile(r'\s*<meta\s+(?:property="og:|name="(?:twitter:|description"))[^>]*>')


def share_tags(game: Game, has_own_image: bool) -> str:
    url = BASE + game.path
    image = f"{url}og.png" if has_own_image else f"{BASE}/images/games/{game.slug}-og.jpg"
    name, tagline = map(escape, game.name_and_tagline["zh"])
    return "\n".join([
        f'    <link rel="canonical" href="{url}">',
        f'    <meta name="description" content="{tagline}">',
        '    <meta property="og:type" content="website">',
        f'    <meta property="og:url" content="{url}">',
        f'    <meta property="og:title" content="{name}">',
        f'    <meta property="og:description" content="{tagline}">',
        f'    <meta property="og:image" content="{image}">',
        '    <meta name="twitter:card" content="summary_large_image">',
    ])


def publish(game: Game) -> str:
    source = SOURCE / game.slug
    build = subprocess.run(["npm", "run", "build"], cwd=source, capture_output=True, text=True,
                           env={**os.environ, "SITE_URL": BASE + game.path})
    if build.returncode != 0:
        raise SystemExit(f"{game.slug} build failed\n{build.stdout}{build.stderr}")
    target = ROOT / "public" / "games" / game.slug
    shutil.rmtree(target, ignore_errors=True)
    shutil.copytree(source / "dist", target)
    page = target / "index.html"
    html = SOCIAL_META.sub("", page.read_text(encoding="utf-8"))
    tags = share_tags(game, (target / "og.png").exists())
    page.write_text(html.replace("  </head>", f"{tags}\n  </head>", 1), encoding="utf-8")
    return game.slug


if __name__ == "__main__":
    requested = set(sys.argv[1:])
    unknown = requested - {game.slug for game in GAMES}
    if unknown:
        raise SystemExit(f"unknown games: {', '.join(sorted(unknown))}")
    selected = [game for game in GAMES if not requested or game.slug in requested]
    with ThreadPoolExecutor(max_workers=4) as pool:
        for slug in pool.map(publish, selected):
            print("published", slug)
