"""Render the staff project guide for the CRM documentation page."""

import html
import re
from pathlib import Path

from django.conf import settings

DOC_PATH = Path(settings.BASE_DIR) / "docs" / "PROJECT_DOCUMENTATION.md"

_LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
_BOLD = re.compile(r"\*\*(.+?)\*\*")
_CODE = re.compile(r"`([^`]+)`")


def _inline(text):
    escaped = html.escape(text)

    def link(match):
        label, href = match.group(1), match.group(2)
        if href.startswith(("http://", "https://", "/")):
            return f'<a href="{html.escape(href, quote=True)}">{label}</a>'
        return label

    escaped = _LINK.sub(link, escaped)
    escaped = _CODE.sub(r"<code>\1</code>", escaped)
    escaped = _BOLD.sub(r"<strong>\1</strong>", escaped)
    return escaped


def _table(rows):
    body = []
    for index, row in enumerate(rows):
        cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
        if index == 1 and all(set(cell) <= {"-", ":", " "} for cell in cells):
            continue
        tag = "th" if index == 0 else "td"
        body.append("<tr>" + "".join(f"<{tag}>{_inline(cell)}</{tag}>" for cell in cells) + "</tr>")
    return '<div class="d-doc__table"><table>' + "".join(body) + "</table></div>"


def _heading_id(text, used):
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "section"
    base = slug
    count = 2
    while slug in used:
        slug = f"{base}-{count}"
        count += 1
    used.add(slug)
    return slug


def render_documentation(source):
    lines = source.splitlines()
    html_parts = []
    toc = []
    used_ids = set()
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("```"):
            block = []
            index += 1
            while index < len(lines) and not lines[index].startswith("```"):
                block.append(lines[index])
                index += 1
            html_parts.append("<pre><code>" + html.escape("\n".join(block)) + "</code></pre>")
            index += 1
            continue
        if line.startswith("|"):
            rows = []
            while index < len(lines) and lines[index].startswith("|"):
                rows.append(lines[index])
                index += 1
            html_parts.append(_table(rows))
            continue
        if line.startswith("### "):
            title = line[4:]
            html_parts.append(f'<h3 id="{_heading_id(title, used_ids)}">{_inline(title)}</h3>')
        elif line.startswith("## "):
            title = line[3:]
            heading_id = _heading_id(title, used_ids)
            toc.append({"id": heading_id, "title": title})
            html_parts.append(f'<h2 id="{heading_id}">{_inline(title)}</h2>')
        elif line.startswith("# "):
            html_parts.append(f"<h1>{_inline(line[2:])}</h1>")
        elif line.startswith("- "):
            items = []
            while index < len(lines) and lines[index].startswith("- "):
                items.append(f"<li>{_inline(lines[index][2:])}</li>")
                index += 1
            html_parts.append("<ul>" + "".join(items) + "</ul>")
            continue
        elif re.match(r"\d+\. ", line):
            items = []
            while index < len(lines) and re.match(r"\d+\. ", lines[index]):
                items.append(f"<li>{_inline(re.sub(r'^\d+\. ', '', lines[index]))}</li>")
                index += 1
            html_parts.append("<ol>" + "".join(items) + "</ol>")
            continue
        elif line.strip():
            html_parts.append(f"<p>{_inline(line)}</p>")
        index += 1
    return "\n".join(html_parts), toc


def documentation_page():
    return render_documentation(DOC_PATH.read_text(encoding="utf-8"))
