"""Check the research notebook under ideas/ and repository-local Markdown links, without network.

    python tools/ideas_check.py

Adapted from QuantizeMath research/minimax-rotation-feedback experiments/ideas_check.py. Every folder under ideas/
needs a README.md that is linked from ideas/README.md, has the six headings in order (Trực giác, Công thức, Bằng chứng,
Thực thi, Điều kiện quyết định, Bàn giao) and ends with a transfer prompt (a '> ' quote or a ```text block).
Top-level folders must be named NN-name (two digits). Every relative link in *.md files must resolve.
"""
import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
IDEAS = ROOT / "ideas"
HEADINGS = ("Trực giác", "Công thức", "Bằng chứng", "Thực thi", "Điều kiện quyết định", "Bàn giao")


def without_code_spans(text):
    """Mask spans within paragraphs/list items, not across separate blocks.

    Handle ordinary unquoted list markers, including markers nested on one
    line, and reset their context at ATX headings, thematic breaks and complete
    one-line HTML comments. This is not a full CommonMark block parser.
    """
    span = re.compile(r"(?<!`)(`+)(?!`)(?:(?!\n[ \t]*\n)[\s\S])*?(?<!`)\1(?!`)")
    marker_re = re.compile(r"^( *)([-+*]|[0-9]{1,9}[.)])(?:( +)(.*)|$)")
    output, paragraph, items = [], [], []  # content column of each open item
    empty_item = False

    def flush():
        output.append(span.sub("``", "".join(paragraph)))
        paragraph.clear()

    def block_boundary(content):
        return (re.match(r"#{1,6}(?:[ \t]|$)", content)
                or re.fullmatch(r"(?:\*[ \t]*){3,}|(?:-[ \t]*){3,}|(?:_[ \t]*){3,}", content)
                or (content.startswith("<!--") and "-->" in content))

    for line in text.splitlines(keepends=True):
        if not line.strip():
            flush()
            if empty_item:
                # A blank line closes an item with no blocks; keep its parents.
                items.pop()
            empty_item = False
            output.append(line)
            continue
        empty_item = False
        expanded = line.rstrip("\r\n").expandtabs(4)
        indent = len(expanded) - len(expanded.lstrip(" "))
        parents = [end for end in items if end <= indent]
        base = parents[-1] if parents else 0
        if indent - base <= 3 and block_boundary(expanded[indent:]):
            flush()
            items = parents
            output.append(span.sub("``", line))
            continue
        marker = marker_re.match(expanded)
        if marker:
            token = marker[2]
            ordered = token[0].isdigit()
            leaves_item = len(parents) < len(items)
            interrupts = bool(marker[4]) and (not ordered or int(token[:-1]) == 1)
            if indent - base <= 3 and (not paragraph or leaves_item or interrupts):
                flush()
                items = parents
                offset = 0
                while marker:
                    padding = len(marker[3]) if marker[4] else 1
                    content = offset + len(marker[1]) + len(marker[2]) + (padding if padding <= 4 else 1)
                    items.append(content)
                    if not marker[4]:
                        output.append(line)
                        empty_item = True
                        break
                    tail = expanded[content:]
                    nested_indent = len(tail) - len(tail.lstrip(" "))
                    if nested_indent <= 3 and block_boundary(tail[nested_indent:]):
                        output.append(span.sub("``", line))
                        break
                    marker = marker_re.match(tail) if nested_indent <= 3 else None
                    if marker:
                        # A new item's first block may itself be another list.
                        offset = content
                        continue
                    paragraph.append(line)
                continue
        if not paragraph:
            items = parents
        paragraph.append(line)
    flush()
    return "".join(output)


def check():
    errors = []
    index = (IDEAS / "README.md").read_text(encoding="utf-8") if (IDEAS / "README.md").is_file() else ""
    if not index:
        errors.append("Missing ideas/README.md")
    folders = sorted(p for p in IDEAS.rglob("*") if p.is_dir()
                     and not any(s.startswith((".", "__")) for s in p.relative_to(IDEAS).parts))
    primary = [x for x in folders if x.parent == IDEAS]
    for p in primary:
        if not re.match(r"^\d{2}-", p.name):
            errors.append(f"Top-level idea folder must be named NN-name: {p.name}")
    for folder in folders:
        p = folder / "README.md"
        rel = p.relative_to(IDEAS)
        if not p.is_file() or f"]({rel.as_posix()})" not in index:
            errors.append(f"Missing or not indexed: {rel}")
            continue
        data = p.read_text(encoding="utf-8")
        last = -1
        for title in HEADINGS:
            pos = data.find(f"\n## {title}\n")
            if pos <= last:
                errors.append(f"Missing or out-of-order heading {title} in {rel}")
            last = max(last, pos)   # a missing heading must not reset the order check
        if not re.search(r"^(?:> |```text\n)\S", data[last:], re.M):
            errors.append(f"No transfer prompt in {rel}")
    links = 0
    for p in ROOT.rglob("*.md"):
        if {".git", "node_modules", ".venv", "venv"} & set(p.relative_to(ROOT).parts):
            continue
        # Links shown as code are examples. Reference definitions ([id]: path) are links too.
        text = re.sub(r"^ {0,3}(`{3,}(?=[^`\n]*$)|~{3,}).*?^ {0,3}\1[`~]*[ \t]*$", "", p.read_text(encoding="utf-8"), flags=re.M | re.S)
        text = without_code_spans(text)
        for href in (re.findall(r"\[[^\]\n]+\]\(((?:[^()\n]|\([^()\n]*\))+)\)", text)
                     + re.findall(r"^ {0,3}\[(?!\^)[^\]\n]+\]:[ \t]*(<[^>\n]*>|\S+)[ \t]*(?:[\"'(].*)?$", text, re.M)):
            href = href.strip()
            href = href[1:href.index(">")] if href.startswith("<") and ">" in href else re.sub(r"\s+[\"'].*$", "", href)
            if href.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = (p.parent / unquote(href.split("#")[0])).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                errors.append(f"{p.relative_to(ROOT)} -> {href}")
            links += 1
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"{len(primary)} directions, {len(folders) - len(primary)} subtopics, {links} local links OK (anchors not checked)")


if __name__ == "__main__":
    check()
