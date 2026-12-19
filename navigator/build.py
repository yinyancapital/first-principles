#!/usr/bin/env python3
"""Build navigator/index.html from the markdown files in this repo.

Usage: python3 navigator/build.py
"""
import json
import os
import posixpath
import re
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(HERE, "index.html")
DOCS_OUT = os.path.join(ROOT, "docs", "index.html")
SKIP_FILES = {"audit.md"}
SKIP_DIRS = {".git", "navigator", "node_modules"}

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
ROMAN_RE = re.compile(r"^\(([ivxl]+)\)\.\s*(.*)$")


def roman_value(s):
    vals = {"i": 1, "v": 5, "x": 10, "l": 50, "c": 100}
    total = 0
    prev = 0
    for ch in reversed(s):
        v = vals.get(ch, 0)
        if v < prev:
            total -= v
        else:
            total += v
            prev = v
    return total


def strip_md(text):
    """Remove links and emphasis so the value is plain text."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    return text.strip()


def section_of(rel):
    if rel == "readme.md":
        return "root"
    if rel == "soul.md":
        return "soul"
    first = rel.split("/")[0]
    m = ROMAN_RE.match(first)
    return (m.group(2) if m else first).strip().lower()


def title_of(rel, text):
    h1 = ""
    for line in text.splitlines():
        if line.startswith("# "):
            h1 = line[2:].strip()
            break
    if rel == "readme.md":
        return "first principles"
    if rel == "soul.md":
        return "soul"
    name = rel.split("/")[-2] if rel.endswith("/readme.md") else rel[:-3]
    m = ROMAN_RE.match(name)
    if m:
        name = m.group(2)
    name = name.replace("-", " ")
    if not h1 or "—" in h1 or "first principles" in h1.lower():
        return name
    return h1.rstrip(".")


def order_key(rel):
    dirs = rel.split("/")[:-1]
    key = []
    for d in dirs:
        m = ROMAN_RE.match(d)
        if m:
            key.append((roman_value(m.group(1)), m.group(2)))
        else:
            key.append((999, d))
    return key


def extract_definition(text):
    m = re.search(r"^##\s+what (?:is|are)\b.*$", text, re.M | re.I)
    if not m:
        return ""
    rest = text[m.end():]
    nxt = re.search(r"^##\s", rest, re.M)
    block = rest[: nxt.start()] if nxt else rest
    d = re.search(r"\*\*(.+?)\*\*\s*=\s*\*\*(.+?)\*\*", block, re.S)
    if d:
        return strip_md(d.group(2))
    return ""


def extract_formula(text):
    heads = list(re.finditer(r"^##\s+.*summary.*$", text, re.M | re.I))
    if not heads:
        return ""
    rest = text[heads[-1].end():]
    f = re.search(r"\*\*(.+?)\*\*", rest, re.S)
    return strip_md(f.group(1)) if f else ""


def main():
    files = []
    for d, dirs, fs in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not x.startswith(".")]
        for f in fs:
            if not f.endswith(".md"):
                continue
            rel = os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, "/")
            if rel in SKIP_FILES:
                continue
            files.append(rel)
    files.sort(key=order_key)

    raw = {}
    for rel in files:
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            raw[rel] = fh.read()
    file_set = set(files)

    nodes = []
    for rel in files:
        text = raw[rel]
        if rel in ("readme.md", "soul.md"):
            parent = None
            depth = 0
        else:
            d = posixpath.dirname(rel)
            pd = posixpath.dirname(d)
            cand = (pd + "/readme.md") if pd else "readme.md"
            parent = cand if cand in file_set else None
            depth = len(d.split("/"))
        links = []
        for href in LINK_RE.findall(text):
            href = href.split("#")[0]
            if not href or href.startswith(("http:", "https:", "mailto:")):
                continue
            target = urllib.parse.unquote(href)
            if target.startswith("/"):
                target = posixpath.normpath(target.lstrip("/"))
            else:
                base = posixpath.dirname(rel) or "."
                target = posixpath.normpath(posixpath.join(base, target))
            if target in file_set and target != rel and target not in links:
                links.append(target)
        nodes.append({
            "id": rel,
            "file": rel,
            "title": title_of(rel, text),
            "section": section_of(rel),
            "depth": depth,
            "parent": parent,
            "def": extract_definition(text),
            "formula": extract_formula(text),
            "links": links,
            "content": text,
            "order": order_key(rel),
        })

    data = {"nodes": nodes}
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")

    with open(os.path.join(HERE, "template.html"), encoding="utf-8") as fh:
        tpl = fh.read()
    out = tpl.replace("/*__DATA__*/null", payload)
    for path in (OUT, DOCS_OUT):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(out)
    print(f"built {OUT} and {DOCS_OUT} from {len(nodes)} pages ({len(out)} bytes)")


if __name__ == "__main__":
    main()
