"""Build and validate the allowlisted public site."""
import argparse
import json
from pathlib import Path
import re
import shutil
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ("index.html", "style.css")


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.assets = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ("href", "src") and value:
                self.assets.append(value)


def validate(directory, revision):
    expected = set(PUBLIC) | {"revision.json"}
    actual = {str(p.relative_to(directory)) for p in directory.rglob("*") if p.is_file()}
    if actual != expected:
        raise ValueError(f"Unexpected inventory: missing {expected - actual}, extra {actual - expected}")
    if any((directory / name).is_symlink() for name in expected):
        raise ValueError("Symlinks are not public files")
    if json.loads((directory / "revision.json").read_text()) != {"revision": revision}:
        raise ValueError("Source revision mismatch")
    if not (directory / "style.css").read_text().strip():
        raise ValueError("Empty stylesheet")
    parser = Links()
    parser.feed((directory / "index.html").read_text())
    for asset in parser.assets:
        if asset not in {"./" + name for name in PUBLIC}:
            raise ValueError(f"Invalid asset: {asset}")
    if "./style.css" not in parser.assets:
        raise ValueError("Missing stylesheet reference")


def build(source, output, revision):
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", revision):
        raise ValueError("Expected full commit ID")
    for name in PUBLIC:
        if not (source / name).is_file() or (source / name).is_symlink():
            raise ValueError(f"Missing or unsafe source: {name}")
    output.mkdir(parents=True, exist_ok=False)
    for name in PUBLIC:
        shutil.copyfile(source / name, output / name)
    (output / "revision.json").write_text(json.dumps({"revision": revision}) + "\n")
    validate(output, revision)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--source", type=Path, default=ROOT / "site")
    cli.add_argument("--output", type=Path, required=True)
    cli.add_argument("--revision", required=True)
    args = cli.parse_args()
    build(args.source, args.output, args.revision)
