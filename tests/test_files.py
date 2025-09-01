from datetime import datetime, timezone
from pathlib import Path

from app.utils.files import dated_dir, safe_name


def test_safe_name_replaces_disallowed_characters():
    assert safe_name("hello world!.txt") == "hello_world_.txt"


def test_safe_name_allows_safe_characters():
    assert safe_name("file-01.txt") == "file-01.txt"


def test_dated_dir_creates_directory(tmp_path: Path):
    expected = tmp_path / datetime.now(timezone.utc).date().isoformat()
    result = dated_dir(tmp_path)
    assert result == expected
    assert result.is_dir()