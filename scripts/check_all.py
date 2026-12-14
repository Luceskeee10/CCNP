"""Run each collection's offline checks and check repository-relative Markdown paths."""

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def main():
    for check in (
        "scripts/check_practice.py",
        "tools/academy_v2_validate.py",
        "tools/eve_validate.py",
    ):
        subprocess.run([sys.executable, "-E", check], cwd=ROOT, check=True)

    missing = []
    for doc in sorted(ROOT.rglob("*.md")):
        for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            url = urlsplit(link)
            if url.scheme or url.netloc or not url.path:
                continue
            if not (doc.parent / unquote(url.path)).exists():
                missing.append(f"{doc.relative_to(ROOT)} -> {link}")
    if missing:
        raise SystemExit("Missing local paths\n" + "\n".join(missing))
    print("Repository Markdown paths checked")


if __name__ == "__main__":
    main()
