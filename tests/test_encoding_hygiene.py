"""Higiene de encoding: sin BOM ni mojibake en archivos rastreados."""
import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
EXT = (".py", ".html", ".js", ".json", ".md", ".yml", ".yaml", ".toml", ".css")
MOJI = re.compile("[\u00c2\u00c3][\u0080-\u00bf\u0152\u0153\u0160\u0161\u0178\u017d\u017e\u0192\u02c6\u02dc\u2013\u2014\u2018-\u201e\u2020-\u2022\u2026\u2030\u2039\u203a\u20ac\u2122]")


def _files():
    try:
        r = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        pytest.skip("git no disponible")
    names = r.stdout.decode("utf-8").split("\0")
    return [n for n in names if n.lower().endswith(EXT) and (ROOT / n).is_file()]


def test_sin_bom():
    bad = [n for n in _files() if (ROOT / n).read_bytes().startswith(b"\xef\xbb\xbf")]
    assert not bad, bad


def test_sin_mojibake():
    bad = [n for n in _files() if MOJI.search((ROOT / n).read_bytes().decode("utf-8"))]
    assert not bad, bad
