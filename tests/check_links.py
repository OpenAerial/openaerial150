"""Check local Markdown links and the review package file list offline."""

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'\]\(\s*([^\s)]+)|\b(?:href|src|srcset)="([^"]+)"')


def check():
    errors = []
    checked = 0
    for page in ROOT.rglob("*.md"):
        if any(d.startswith(".") or d in ("build", "install", "node_modules")
               for d in page.relative_to(ROOT).parts):
            continue
        fenced = False
        for line_no, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith(("```", "~~~")):
                fenced = not fenced
                continue
            if fenced:
                continue
            for match in LINK.finditer(line):
                url = urlsplit(match.group(1) or match.group(2))
                if url.scheme or url.netloc or not url.path:
                    continue
                checked += 1
                path = (page.parent / unquote(url.path)).resolve()
                if not path.is_relative_to(ROOT) or not path.exists():
                    errors.append(f"{page.relative_to(ROOT)}:{line_no} missing {url.path}")

    release = json.loads((ROOT / "release.json").read_text(encoding="utf-8"))
    paths = [release["selection_manifest"], *release["artifacts"], *release["validation_reports"]]
    for name in paths:
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file() or not path.stat().st_size:
            errors.append(f"release.json: missing or empty {name}")

    if errors:
        sys.exit("\n".join(errors))
    print(f"Checked {checked} local references and {len(paths)} manifest paths")


if __name__ == "__main__":
    check()
