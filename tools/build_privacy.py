"""Rebuild privacy.html from the app repo's docs/play/PRIVACY_POLICY.md.

Usage: python tools/build_privacy.py "D:/android car launcher/docs/play/PRIVACY_POLICY.md"

Handles only what the policy uses: # headings, paragraphs, - lists,
| tables |, **bold** and `code`.
"""
import html
import re
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"([\w.+-]+@[\w-]+\.[\w.]+)", r'<a href="mailto:\1">\1</a>', text)
    return text


def convert(md):
    out, para, items, rows = [], [], [], []
    title = updated = ""

    def flush():
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()
        if items:
            out.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>")
            items.clear()
        if rows:
            head, body = rows[0], [r for r in rows[1:] if not set("".join(r)) <= set("-: ")]
            t = "<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(f'<div class="table-wrap"><div class="table-scroll"><table>{t}</tbody></table></div></div>')
            rows.clear()

    in_short = False
    for line in md.splitlines():
        s = line.strip()
        if s.startswith("# "):
            title = s[2:]
            continue
        if s.startswith("Last updated:"):
            updated = s
            continue
        if s.startswith("#"):
            flush()
            if in_short:
                out.append("</div>")
                in_short = False
            level = len(s) - len(s.lstrip("#"))
            text = s.lstrip("#").strip()
            out.append(f"<h{level}>{inline(text)}</h{level}>")
            if text == "The short version":
                out.append('<div class="summary">')
                in_short = True
        elif s.startswith("- "):
            if para:
                flush()
            items.append(s[2:])
        elif s.startswith("|"):
            if para or items:
                flush()
            rows.append([c.strip() for c in s.strip("|").split("|")])
        elif not s:
            flush()
        else:
            para.append(s)
    flush()
    if in_short:
        out.append("</div>")
    return title, updated, "\n".join(out)


def main():
    src = Path(sys.argv[1] if len(sys.argv) > 1 else "../android car launcher/docs/play/PRIVACY_POLICY.md")
    title, updated, body = convert(src.read_text(encoding="utf-8"))
    # The repo copy points at its own path; on the site, this page is the policy.
    body = body.replace(
        "The current policy is always at <code>docs/play/PRIVACY_POLICY.md</code> in the project&#x27;s repository.",
        "The current policy is always on this page.",
    ).replace(
        "The current policy is always at <code>docs/play/PRIVACY_POLICY.md</code> in the project's repository.",
        "The current policy is always on this page.",
    )
    page = (SITE / "tools" / "privacy.template.html").read_text(encoding="utf-8")
    page = page.replace("{{TITLE}}", html.escape(title)).replace("{{UPDATED}}", html.escape(updated)).replace("{{BODY}}", body)
    (SITE / "public" / "privacy.html").write_text(page, encoding="utf-8")
    print("wrote privacy.html,", updated)


if __name__ == "__main__":
    main()
