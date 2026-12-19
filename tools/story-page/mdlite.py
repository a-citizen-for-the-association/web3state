"""Minimal Markdown helpers shared by the story page builders."""
import html
import re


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
