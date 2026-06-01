"""Tests for storyweaver scanner."""
import os
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from storyweaver import scanner


def _write(path, content):
    with open(path, "w") as f:
        f.write(content)
    return path


def test_find_md_files():
    with tempfile.TemporaryDirectory() as tmp:
        _write(os.path.join(tmp, "a.md"), "# A")
        _write(os.path.join(tmp, "b.md"), "# B")
        _write(os.path.join(tmp, "readme.txt"), "not md")
        os.makedirs(os.path.join(tmp, ".hidden"))
        _write(os.path.join(tmp, ".hidden", "c.md"), "# C")
        files = scanner.find_markdown_files(tmp)
        assert len(files) == 2
        assert all(f.endswith(".md") for f in files)


def test_extract_date_iso():
    dt = scanner.extract_date_from_content("Meeting on 2026-06-01 at 14:30")
    assert dt is not None
    assert dt.year == 2026 and dt.month == 6 and dt.day == 1


def test_extract_date_compact():
    dt = scanner.extract_date_from_content("Log 20260601")
    assert dt is not None
    assert dt.year == 2026 and dt.month == 6 and dt.day == 1


def test_extract_date_none():
    assert scanner.extract_date_from_content("No dates here") is None


def test_extract_title_h1():
    t = chr(35) + " My Great Title" + chr(10) + chr(10) + "some content"
    assert scanner.extract_title(t, "ignored.md") == "My Great Title"


def test_extract_title_fallback():
    assert scanner.extract_title("no heading", "my_file.md") == "my_file"


def test_extract_title_after_yaml():
    t = "---" + chr(10) + "key: val" + chr(10) + "---" + chr(10) + "# Real Title" + chr(10) + "content"
    assert scanner.extract_title(t, "ignored.md") == "Real Title"


def test_agent_references():
    refs = scanner.extract_agent_references("Lin-xiao and Zhao-xin talked")
    assert "Lin-xiao" in refs and "Zhao-xin" in refs


def test_scan_file():
    with tempfile.TemporaryDirectory() as tmp:
        content = "# Test Entry" + chr(10) + chr(10) + "Some content here."
        path = _write(os.path.join(tmp, "test.md"), content)
        entry = scanner.scan_file(path)
        assert entry["title"] == "Test Entry"
        assert entry["filename"] == "test.md"


def test_scan_directory_order():
    with tempfile.TemporaryDirectory() as tmp:
        _write(os.path.join(tmp, "first.md"), "# First" + chr(10) + "Date: 2026-06-01")
        _write(os.path.join(tmp, "second.md"), "# Second" + chr(10) + "Date: 2026-06-02")
        entries = scanner.scan_directory(tmp)
        assert len(entries) == 2
        assert entries[0]["title"] == "First"
        assert entries[1]["title"] == "Second"

