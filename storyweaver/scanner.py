"""Scan a directory of markdown/log files from a multi-agent system."""
import os
import re
import datetime

TIMESTAMP_PATTERNS = [
    re.compile(r"(\d{4}-\d{2}-\d{2})[T ]?(\d{2}:\d{2}(:\d{2})?)?"),
    re.compile(r"(\d{8})\b"),
]
AGENT_NAME_PATTERN = re.compile(r"[A-Z][a-z]+-[a-z]+")


def find_markdown_files(directory):
    results = []
    for root, dirs, files in os.walk(directory):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for f in files:
            if f.endswith(".md"):
                results.append(os.path.join(root, f))
    return sorted(results)


def extract_date_from_content(text):
    for pattern in TIMESTAMP_PATTERNS:
        match = pattern.search(text)
        if match:
            groups = match.groups()
            date_str = groups[0]
            try:
                if re.match(r"\d{8}", date_str):
                    return datetime.datetime.strptime(date_str, "%Y%m%d")
                dt = datetime.datetime.strptime(date_str[:10], "%Y-%m-%d")
                if groups[1]:
                    try:
                        fmt = "%Y-%m-%d %H:%M:%S" if len(groups[1]) > 5 else "%Y-%m-%d %H:%M"
                        dt = datetime.datetime.strptime(f"{date_str[:10]} {groups[1]}", fmt)
                    except ValueError:
                        pass
                return dt
            except (ValueError, IndexError):
                continue
    return None


def extract_title(text, filename):
    # Skip YAML front matter
    start = 0
    first_dash = text.find("---")
    if first_dash == 0:
        second_dash = text.find("---", 3)
        if second_dash > 0:
            start = second_dash + 3
    for line in text[start:].split(chr(10)):
        line = line.strip()
        if line.startswith("# "):
            return line.lstrip("# ").strip()
    return os.path.splitext(os.path.basename(filename))[0]


def extract_agent_references(text):
    matches = set()
    for m in AGENT_NAME_PATTERN.finditer(text):
        matches.add(m.group())
    return sorted(matches)


def scan_file(filepath):
    with open(filepath, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    filename = os.path.basename(filepath)
    title = extract_title(text, filename)
    timestamp = extract_date_from_content(text)
    agent_refs = extract_agent_references(text)
    body = text
    first_h = text.find(chr(10) + "# ")
    if first_h >= 0:
        body = text[first_h:]
    preview = chr(34)
    for line in body.split(chr(10)):
        line = line.strip()
        if line and not line.startswith("#") and not line.startswith("---"):
            preview = line[:200]
            break
    return {
        "filepath": filepath, "filename": filename, "title": title,
        "timestamp": timestamp, "agent_refs": agent_refs,
        "preview": preview, "size": len(text),
    }


def scan_directory(directory):
    files = find_markdown_files(directory)
    entries = [scan_file(f) for f in files]
    entries.sort(key=lambda e: e["timestamp"] or datetime.datetime.min)
    return entries

