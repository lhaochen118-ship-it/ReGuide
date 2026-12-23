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
    """Mask spans within paragraphs/list items, not across separate list items.

    This bounded pass handles ordinary unquoted list markers and indentation;
    it is not a full CommonMark container/block parser.
    """
    span = re.compile(r"(?<!`)(`+)(?!`)(?:(?!\n[ \t]*\n)[\s\S])*?(?<!`)\1(?!`)")
    output, paragraph, items = [], [], []

    def flush():
        output.append(span.sub("``", "".join(paragraph)))
        paragraph.clear()

    for line in text.splitlines(keepends=True):
        if not line.strip():
            flush()
            output.append(line)
            continue
        expanded = line.rstrip("\r\n").expandtabs(4)
        indent = len(expanded) - len(expanded.lstrip(" "))
        marker = re.match(r"^( *)([-+*]|[0-9]{1,9}[.)])(?:( +)(.*)|$)", expanded)
        if marker:
            token = marker[2]
            ordered = token[0].isdigit()
            kind = "ordered" if ordered else token
            parents = [item for item in items if item[1] <= indent]
            siblings = [item for item in items if item[0] <= indent < item[1]]
            base = parents[-1][1] if parents else 0
            same_list = any(item[2] == kind for item in siblings)
            # A non-1 ordered marker cannot interrupt an ordinary paragraph.
            interrupts = bool(marker[4]) and (not ordered or int(token[:-1]) == 1)
            if indent - base <= 3 and (not paragraph or same_list or interrupts):
                flush()
                padding = len(marker[3] or " ")
                content = indent + len(token) + (padding if padding <= 4 else 1)
                items = parents + [(indent, content, kind)]
        elif not paragraph:
            # An unindented paragraph after a blank line leaves the old list.
            items = [item for item in items if item[1] <= indent]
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
