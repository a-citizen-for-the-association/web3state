import html, re, sys

SRC = sys.argv[1]
OUT = sys.argv[2]
text = open(SRC, encoding="utf-8").read()
en_md, ja_md = text.split("\n---\n\n# ストーリー01", 1)
ja_md = "# ストーリー01" + ja_md

LABELS = {
    "Today": "today", "In this state": "here", "New good mechanisms": "good", "New challenges": "challenge",
    "今の世界では": "today", "この国では": "here", "新しく作れる良い仕組み": "good", "新たに発生する課題": "challenge",
}
SCENE_TAGS_EN = ["January", "Every month", "Every month", "Next January", "Year end", "Behind the year", "Spring"]
SCENE_TAGS_JA = ["1月", "毎月", "毎月", "翌年1月", "1年の終わり", "1年の裏で", "春"]


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)  # repo links: keep the text only
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s


def table(rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    head, body = cells[0], cells[2:]
    numeric = [all(re.fullmatch(r"[−\-+]?[\d,]+", r[i]) for r in body if i < len(r)) for i in range(len(head))]
    out = ['<div class="table-wrap"><table>', "<thead><tr>"]
    out += [f'<th class="{"num" if numeric[i] else ""}">{inline(h)}</th>' for i, h in enumerate(head)]
    out.append("</tr></thead><tbody>")
    for r in body:
        out.append("<tr>" + "".join(f'<td class="{"num" if numeric[i] else ""}">{inline(c)}</td>' for i, c in enumerate(r)) + "</tr>")
    out.append("</tbody></table></div>")
    return "\n".join(out)


def blocks(md):
    """Split markdown into simple blocks."""
    lines = md.split("\n")
    i, out = 0, []
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i]); i += 1
            out.append(("table", rows)); continue
        if ln.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(lines[i][2:]); i += 1
            out.append(("list", items)); continue
        if ln.startswith("## "):
            out.append(("h2", ln[3:])); i += 1; continue
        if ln.startswith("# "):
            out.append(("h1", ln[2:])); i += 1; continue
        m = re.fullmatch(r"\*\*(.+?)\*\*", ln.strip())
        if m and m.group(1) in LABELS:
            out.append(("label", m.group(1))); i += 1; continue
        para = [ln]; i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("|", "- ", "#")) and not re.fullmatch(r"\*\*(.+?)\*\*", lines[i].strip()):
            para.append(lines[i]); i += 1
        out.append(("p", " ".join(para)))
    return out


def render(md, lang):
    tags = SCENE_TAGS_EN if lang == "en" else SCENE_TAGS_JA
    bl = blocks(md)
    out, scene_no, in_scene, cards = [], 0, False, []

    def flush_cards():
        nonlocal cards
        if cards:
            out.append('<div class="ledger">' + "".join(cards) + "</div>")
            cards = []

    def close_scene():
        nonlocal in_scene
        flush_cards()
        if in_scene:
            out.append("</section>")
            in_scene = False

    j = 0
    while j < len(bl):
        kind, val = bl[j]
        if kind == "h1":
            j += 1; continue  # page header is rendered separately
        if kind == "p" and val.startswith("**Status:**") or kind == "p" and val.startswith("**ステータス:**"):
            j += 1; continue
        if kind == "h2":
            close_scene()
            m = re.match(r"(?:Scene|場面)\s*(\d+)\.\s*(.*)", val)
            if m:
                scene_no = int(m.group(1))
                title = m.group(2)
                in_scene = True
                out.append(f'<section class="scene" id="{lang}-scene-{scene_no}">')
                out.append(f'<p class="scene-tag"><span class="scene-no">{scene_no}</span>{html.escape(tags[scene_no - 1])}</p>')
                out.append(f"<h2>{inline(title)}</h2>")
            else:
                out.append(f'<section class="front"><h2>{inline(val)}</h2>')
                in_scene = True
            j += 1; continue
        if kind == "label":
            items = bl[j + 1][1] if j + 1 < len(bl) and bl[j + 1][0] == "list" else []
            cls = LABELS[val]
            lis = "".join(f"<li>{inline(x)}</li>" for x in items)
            cards.append(f'<div class="card card-{cls}"><h3>{html.escape(val)}</h3><ul>{lis}</ul></div>')
            j += 2 if items else 1; continue
        flush_cards()
        if kind == "table":
            out.append(table(val))
        elif kind == "list":
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in val) + "</ul>")
        elif kind == "p":
            v = val.strip()
            if re.fullmatch(r"\*[^*].*\*", v) and ("Findings behind" in v or "もとになった気づき" in v):
                out.append(f'<p class="refs">{inline(v.strip("*"))}</p>')
            elif re.fullmatch(r"\*[^*].*\*", v):
                out.append(f'<p class="note">{inline(v.strip("*"))}</p>')
            else:
                out.append(f"<p>{inline(v)}</p>")
        j += 1
    close_scene()
    return "\n".join(out)


def toc(lang):
    tags = SCENE_TAGS_EN if lang == "en" else SCENE_TAGS_JA
    md = en_md if lang == "en" else ja_md
    titles = re.findall(r"^## (?:Scene|場面)\s*\d+\.\s*(.*)$", md, flags=re.M)
    items = "".join(f'<li><a href="#{lang}-scene-{i + 1}"><span class="toc-no">{i + 1}</span><span class="toc-when">{html.escape(tags[i])}</span><span class="toc-title">{inline(t)}</span></a></li>' for i, t in enumerate(titles))
    label = "Scenes" if lang == "en" else "場面"
    return f'<nav class="toc" aria-label="{label}"><p class="toc-label">{label}</p><ol>{items}</ol></nav>'


CSS = open(sys.argv[3], encoding="utf-8").read()
page = f"""<title>佐藤さんの1年</title>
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
      <p class="eyebrow"><span data-lang="ja">web3state ・ ストーリー01 ・ 最初の下書き</span><span data-lang="en">web3state · Story 01 · First draft</span></p>
      <div class="lang-switch" role="group" aria-label="Language">
        <button type="button" id="btn-ja" data-set="ja" aria-pressed="true">日本語</button>
        <button type="button" id="btn-en" data-set="en" aria-pressed="false">English</button>
      </div>
    </div>
    <h1><span data-lang="ja">佐藤さんの1年</span><span data-lang="en">Sato's year</span></h1>
    <p class="lede"><span data-lang="ja">ブロックチェーンの上に作り直された日本で、会社員の佐藤さんが過ごす2027年。給与、家賃、買い物、保険料、そして税。場面1〜5はPoCで実際に動かした出来事で、数字はそのエビデンスによる。</span><span data-lang="en">2027 in a Japan rebuilt on a blockchain, as lived by Sato, a company employee: salary, rent, shopping, premiums and tax. Scenes 1–5 were run in the PoC, and the figures come from its evidence.</span></p>
  </header>
  <div class="layout">
    <aside class="side">
      <div data-lang="ja">{toc("ja")}</div>
      <div data-lang="en">{toc("en")}</div>
    </aside>
    <main class="story">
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
