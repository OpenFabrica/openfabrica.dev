# openfabrica.dev

OpenFabrica 官网，静态站点，部署在 Cloudflare Workers（Static Assets）上。

## 目录

- `public/`：站点文件（index.html、404、字体、图标、OG 图）
- `public/robots.txt`、`sitemap.xml`：搜索引擎（SEO）
- `public/llms.txt`、`llms-full.txt`：给 AI 搜索 / 大模型读的站点摘要（GEO）
- `public/_headers`：安全头与缓存策略
- `src/index.js`：www → 根域名 301 跳转，其余请求走静态资源
- `wrangler.jsonc`：Worker 配置，绑定 openfabrica.dev 和 www.openfabrica.dev

## 游戏

- `games.py`：游戏清单、三种语言的名称和简介，以及 `/games/` 主页模板
- `sync_games.py`：构建 `../games` 里的游戏，复制到 `public/games/<目录>/`，并写入分享信息
- `public/images/games/`：`<目录>.jpg` 是卡片图，`<目录>-og.jpg` 是分享大图，`index-og-<语言>.jpg` 是游戏首页的分享大图

更新一款游戏：运行 `python3 sync_games.py <目录>`，再部署。

加一款游戏：在 `games.py` 加一项并写上分类，放好两张图，运行 `python3 sync_games.py <目录>` 和 `python3 build.py`。再更新 `sitemap.xml`、`llms.txt` 和 `llms-full.txt`。

## 本地预览与部署

```bash
npx wrangler dev      # 本地预览
npx wrangler deploy   # 部署到 Cloudflare
```

推到 GitHub 后，`.github/workflows/deploy.yml` 会在 main 分支有提交时自动部署，需要在仓库 Secrets 里配置 `CLOUDFLARE_API_TOKEN` 和 `CLOUDFLARE_ACCOUNT_ID`。

改了 `styles.css`、`app.js`、`games-catalog.js` 或图片后，运行 `python3 build.py`。它会更新地址里的内容指纹，让浏览器取到新文件。

## 更新内容时记得同步

改了项目介绍或 FAQ，要一起改这几处，保持一致：
1. `public/index.html` 页面正文
2. `index.html` 里 `application/ld+json` 结构化数据（项目列表与 FAQPage）
3. `public/llms.txt` 和 `public/llms-full.txt`
4. `public/sitemap.xml` 里的 `lastmod`
