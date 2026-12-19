# Story page builder

Builds the readable, bilingual web page of a story narrative (for example `docs/poc/story-01-narrative.md`) as a single HTML file. The user wants to publish this page together with the paper (2026-12-19).

```sh
python3 tools/story-page/build_page.py docs/poc/story-01-narrative.md /path/to/out.html tools/story-page/page.css
```

The narrative file must have the English part first and the Japanese part after `---` and a heading starting `# ストーリー01`. Scene headings are `## Scene N. ...` / `## 場面N. ...`; the four labelled lists at the end of each scene become cards. Scene tags (month labels) are set in `build_page.py`. Draft published privately as an Artifact: https://claude.ai/artifact/B3h8TneETHhDfybWD5gJFt

## Paper summary page

```sh
python3 tools/story-page/build_summary.py docs/poc/story-01-paper-summary.md /path/to/out.html tools/story-page/page.css tools/story-page/summary.css
```

Numbered sections `## N. ...` become the table of contents; section 3 gets a strip of key figures (set in `build_summary.py`, from the evidence); in section 5, paragraphs starting `**(1)`, `**(2)`, `**(3)` start the three kinds of challenge, and `*Today:*` becomes a tag. Shared Markdown helpers are in `mdlite.py`. Draft published privately: https://claude.ai/artifact/9TKvh14GHqPxRBFZ29jZn5

---

# 物語のページの生成(日本語)

物語のファイル(例: `docs/poc/story-01-narrative.md`)から、読みやすい日英2言語のウェブページを1つのHTMLファイルとして作る。ユーザーは、このページを論文と共に公表したいと考えている(2026-12-19)。

使い方は上のコマンドのとおり。物語のファイルは、英語の部分が先、`---` と `# ストーリー01` で始まる見出しの後に日本語の部分を置く。場面の見出しは `## Scene N. ...` / `## 場面N. ...`。各場面の最後にある4つの見出し付きの一覧が、カードになる。場面の時期のラベルは `build_page.py` の中で定めている。下書きは非公開のArtifactとして公開済み: https://claude.ai/artifact/B3h8TneETHhDfybWD5gJFt

## 論文向けの要約のページ

使い方は英語の部分のコマンドのとおり。番号付きの節 `## N. ...` が目次になる。第3節の上に主要な数字の帯を置く(数字は `build_summary.py` の中で、エビデンスから定めている)。第5節では、`**(1)`、`**(2)`、`**(3)` で始まる段落が3種類の課題の始まりになり、`*今は:*` はタグになる。共通のMarkdownの処理は `mdlite.py` にある。下書きは非公開で公開済み: https://claude.ai/artifact/9TKvh14GHqPxRBFZ29jZn5
