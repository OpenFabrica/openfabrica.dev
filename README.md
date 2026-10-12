# openfabrica.dev

OpenFabrica 官网，静态站点，部署在 Cloudflare Workers（Static Assets）上。

## 目录

- `public/`：站点文件（index.html、404、字体、图标、OG 图）
- `public/robots.txt`、`sitemap.xml`：搜索引擎（SEO）
- `public/llms.txt`、`llms-full.txt`：给 AI 搜索 / 大模型读的站点摘要（GEO）
- `public/_headers`：安全头与缓存策略
- `src/index.js`：www → 根域名 301 跳转，其余请求走静态资源
- `wrangler.jsonc`：Worker 配置，绑定 openfabrica.dev 和 www.openfabrica.dev

## 本地预览与部署

```bash
npx wrangler dev      # 本地预览
npx wrangler deploy   # 部署到 Cloudflare
```

推到 GitHub 后，`.github/workflows/deploy.yml` 会在 main 分支有提交时自动部署，需要在仓库 Secrets 里配置 `CLOUDFLARE_API_TOKEN` 和 `CLOUDFLARE_ACCOUNT_ID`。

## 更新内容时记得同步

改了项目介绍或 FAQ，要一起改这几处，保持一致：
1. `public/index.html` 页面正文
2. `index.html` 里 `application/ld+json` 结构化数据（项目列表与 FAQPage）
3. `public/llms.txt` 和 `public/llms-full.txt`
4. `public/sitemap.xml` 里的 `lastmod`
