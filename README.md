# AcaDocs

课程知识库站点。编排方式与 [OI-wiki](https://github.com/OI-wiki/OI-wiki) 一致：

> **手写 Markdown → MkDocs 渲染 → 静态 HTML → gh-pages**

## 结构

```
calculus/                  一课一目录
  docs/**.md               中文页面的唯一源（手写，任何脚本都不改写）
  docs_en/**.md            英文页面的唯一源（docs_en/assets 是 ../docs/assets 的符号链接）
  mkdocs.yml              中文站配置 + nav（手工维护）
  mkdocs_en.yml           英文站配置 + nav
  launchers/              该站的本地启动器（launcher.py / 打开知识库.command|.bat）
linear-algebra/            同上

index/                     共享索引页（index.html、favicon.png、_index_server.py、启动索引.*）
scripts/build.py           只渲染：mkdocs build → dist/，补旧 .html 存根、拷索引页与启动器
scripts/check_links.py     全站内部链接检查，有死链则 exit 1（CI gate）
scripts/qa_add.py          往 qa-<theme>.md 追加一条答疑（纯 append，不改旧条目）
requirements.txt           构建依赖
```

## 改内容

直接改 `calculus/docs/**/*.md` 或 `linear-algebra/docs*/**/*.md`。
页面标题与层级写在 md 里；侧边栏顺序在对应 `mkdocs.yml` 的 `nav:` 里手工维护。
**没有生成 md 的脚本** —— 任何 `build_wiki_prose.py` 之类的旧构建器都不再属于本项目。

## 本地构建与预览

```bash
pip install -r requirements.txt
python scripts/build.py --clean        # 产物在 dist/
python scripts/check_links.py dist     # 死链检查
cd dist && python3 -m http.server 8080 # 预览 http://127.0.0.1:8080/
```

## 发布

`main` 上只有源，没有产物；GitHub Pages 的发布源是 **`gh-pages`** 分支。

`.github/workflows/build.yml` 在 push 到 `main` 时自动：装依赖 → `build.py` → `check_links.py`
→ `peaceiris/actions-gh-pages` 把 `dist/` 推到 `gh-pages`（orphan，每次单提交）。

> 该工作流需要 token 带 `workflow` scope 才能推送。若当前凭证只有 `repo` scope，
> 可在 GitHub 网页端添加，或本地构建后用
> `python scripts/build.py && git push` 走 `gh-pages` 分支手动发布。

## URL 约定

- 目录式：`Calculus/limits/epsilon-delta/`，不是 `.html` 也不是 `/index.html`
  （`use_directory_urls: true`，`site_url` 带真实前缀，canonical/sitemap 由 MkDocs 直接生成）
- 旧书签：`Calculus/limits/epsilon-delta.html` 保留 200 跳转存根
- 英文站在 `.../<Course>/en/`
