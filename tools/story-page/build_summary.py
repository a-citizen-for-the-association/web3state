"""Build the readable bilingual page of a story's paper summary.

Usage: python3 tools/story-page/build_summary.py docs/poc/story-01-paper-summary.md out.html tools/story-page/page.css tools/story-page/summary.css
The summary file has the English part first, then "---" and a heading starting "# ストーリー01".
"""
import html
import re
import sys

from mdlite import inline, table

SRC, OUT, CSS_BASE, CSS_SUMMARY = sys.argv[1:5]
text = open(SRC, encoding="utf-8").read()
en_md, ja_md = text.split("\n---\n\n# ストーリー01", 1)
ja_md = "# ストーリー01" + ja_md

# Key figures shown above the sections. Values from evidence/story-01-salary-year/comparison.md and assessment.md.
FIGURES = {
    "en": [
        ("206,400 → 190,500", "income tax + resident tax (yen), today → run", "mechanism 0, rule (a) −15,900"),
        ("0", "banks in the year's 98 transfers and the refund", "banks stay at the gate"),
        ("0", "statements A had to make", "the refund was recognised by its contract"),
        ("≈ 1 year earlier", "resident tax paid 2028-01-15", "today: June 2028 – May 2029"),
    ],
    "ja": [
        ("206,400 → 190,500", "所得税と住民税(円)、今 → 実行", "仕組みの差0、ルール(a)の差−15,900"),
        ("0", "1年の98回の送金と返金に関わった銀行", "銀行は入口に残る"),
        ("0", "Aがした申出", "返金は、払ったコントラクトで見分けた"),
        ("約1年早く", "住民税を2028-01-15に払う", "今は2028年6月〜2029年5月"),
    ],
}
KIND_CLASS = {"1": "premise", "2": "design", "3": "risk"}


def lists(lines, i):
    """Parse a (possibly nested) bullet or numbered list starting at lines[i]."""
    ordered = bool(re.match(r"\d+\. ", lines[i]))
    items = []
    while i < len(lines):
        ln = lines[i]
        m = re.match(r"(\d+\.|-) (.*)", ln)
        if m and (bool(re.match(r"\d+\.", m.group(1))) == ordered):
            items.append([m.group(2), []]); i += 1; continue
        m2 = re.match(r"  - (.*)", ln)
        if m2 and items:
            items[-1][1].append(m2.group(1)); i += 1; continue
        break
    tag = "ol" if ordered else "ul"
    out = [f"<{tag}>"]
    for body, subs in items:
        sub = "<ul>" + "".join(f"<li>{today(inline(x))}</li>" for x in subs) + "</ul>" if subs else ""
        out.append(f"<li>{today(inline(body))}{sub}</li>")
    out.append(f"</{tag}>")
    return "\n".join(out), i


def today(s):
    """Mark the "Today:" comparison inside a challenge."""
    return re.sub(r"<em>(Today|今は):</em>", r'<span class="today-tag">\1</span>', s)


def render(md, lang):
    lines = md.split("\n")
    out, i, sec, group_open, section_open = [], 0, None, False, False

    def close_group():
        nonlocal group_open
        if group_open:
            out.append("</div>"); group_open = False

    while i < len(lines):
        ln = lines[i]
        if not ln.strip() or ln.startswith("# "):
            i += 1; continue
        if ln.startswith("**Status:**") or ln.startswith("**ステータス:**"):
            i += 1; continue
        if ln.startswith("## "):
            close_group()
            if sec == "5":
                out.append("</div>")
            if section_open:
                out.append("</section>")
            title = ln[3:]
            m = re.match(r"(\d)\. (.*)", title)
            sec = m.group(1) if m else "map"
            out.append(f'<section class="sec sec-{sec}" id="{lang}-sec-{sec}">')
            if m:
                out.append(f'<h2><span class="sec-no">{sec}</span>{inline(m.group(2))}</h2>')
            else:
                out.append(f"<h2>{inline(title)}</h2>")
            section_open = True
            if sec == "3":
                out.append(figures(lang))
            if sec == "5":
                out.append('<div class="kinds">')
            i += 1; continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i]); i += 1
            out.append(table(rows)); continue
        if re.match(r"(\d+\.|-) ", ln):
            block, i = lists(lines, i)
            out.append(block); continue
        m = re.match(r"\*\*\((\d)\) (.+?)\*\*\s*(.*)", ln)
        if m and sec == "5":
            close_group()
            out.append(f'<div class="kind kind-{KIND_CLASS[m.group(1)]}"><h3><span class="kind-no">{m.group(1)}</span>{inline(m.group(2))}</h3>')
            if m.group(3):
                out.append(f'<p class="kind-note">{inline(m.group(3))}</p>')
            group_open = True
            i += 1; continue
        para = [ln]; i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("|", "- ", "#", "**(")) and not re.match(r"\d+\. ", lines[i]):
            para.append(lines[i]); i += 1
        out.append(f"<p>{inline(' '.join(para))}</p>")
    close_group()
    if sec == "5":
        out.append("</div>")
    if section_open:
        out.append("</section>")
    return "\n".join(out)


def figures(lang):
    cells = "".join(
        f'<div class="fig"><p class="fig-v">{html.escape(v)}</p><p class="fig-l">{html.escape(l)}</p><p class="fig-n">{html.escape(n)}</p></div>'
        for v, l, n in FIGURES[lang])
    return f'<div class="figs">{cells}</div>'


def toc(md, lang):
    heads = re.findall(r"^## (.*)$", md, flags=re.M)
    items = []
    for h in heads:
        m = re.match(r"(\d)\. (.*)", h)
        key = m.group(1) if m else "map"
        no = m.group(1) if m else "→"
        items.append(f'<li><a href="#{lang}-sec-{key}"><span class="toc-no">{no}</span><span class="toc-title">{inline(m.group(2) if m else h)}</span></a></li>')
    label = "Sections" if lang == "en" else "目次"
    return f'<nav class="toc" aria-label="{label}"><p class="toc-label">{label}</p><ol>{"".join(items)}</ol></nav>'


CSS = open(CSS_BASE, encoding="utf-8").read() + "\n" + open(CSS_SUMMARY, encoding="utf-8").read()
page = f"""<title>佐藤さんの1年 論文要約</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@600;800&family=Noto+Sans+JP:wght@400;500;700&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>
{CSS}
</style>
<div class="page">
  <header class="masthead">
    <div class="masthead-top">
      <p class="eyebrow"><span data-lang="ja">web3state ・ ストーリー01 ・ 論文向けの要約 ・ 下書き</span><span data-lang="en">web3state · Story 01 · Paper summary · Draft</span></p>
      <div class="lang-switch" role="group" aria-label="Language">
        <button type="button" id="btn-ja" data-set="ja" aria-pressed="true">日本語</button>
        <button type="button" id="btn-en" data-set="en" aria-pressed="false">English</button>
      </div>
    </div>
    <h1><span data-lang="ja">会社員の1年と、公開データからの税額計算</span><span data-lang="en">An employee's year, tax computed from public data</span></h1>
    <p class="lede"><span data-lang="ja">物語「佐藤さんの1年」と同じ1年を、論文向けにまとめたもの。記号はエビデンスに合わせ、A(会社員)、X(勤務先)、B(大家)、Y(スーパー)とする。[観察]は実行で観察した結果、[考察]は推論で、検証していない。</span><span data-lang="en">The same year as the narrative "Sato's year", summarised for the paper. Symbols follow the evidence: A (employee), X (employer), B (landlord), Y (supermarket). [O] marks results observed in the run; [C] marks inferences not tested.</span></p>
  </header>
  <div class="layout">
    <aside class="side">
      <div data-lang="ja">{toc(ja_md, "ja")}</div>
      <div data-lang="en">{toc(en_md, "en")}</div>
    </aside>
    <main class="story summary">
      <article data-lang="ja" lang="ja">{render(ja_md, "ja")}</article>
      <article data-lang="en" lang="en">{render(en_md, "en")}</article>
    </main>
  </div>
</div>
<script>
(function () {{
  var root = document.documentElement;
  function setLang(l) {{
    root.setAttribute("data-lang", l);
    document.getElementById("btn-ja").setAttribute("aria-pressed", l === "ja");
    document.getElementById("btn-en").setAttribute("aria-pressed", l === "en");
    try {{ localStorage.setItem("sato-lang", l); }} catch (e) {{}}
  }}
  var saved = null;
  try {{ saved = localStorage.getItem("sato-lang"); }} catch (e) {{}}
  setLang(saved === "en" ? "en" : "ja");
  document.querySelectorAll(".lang-switch button").forEach(function (b) {{
    b.addEventListener("click", function () {{ setLang(b.getAttribute("data-set")); }});
  }});
}})();
</script>
"""
open(OUT, "w", encoding="utf-8").write(page)
print("written", len(page))
