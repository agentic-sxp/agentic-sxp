"""Render and validate the reviewed public guide."""
import argparse
import json
from pathlib import Path
import re
import shutil
from html.parser import HTMLParser
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGES = {"README.md": "index.html", "consistency.md": "consistency.html"}
ASSETS = ["integrated-declaration.txt", *[str(p.relative_to(ROOT)) for p in sorted((ROOT / "diagrams").glob("*.svg"))]]


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.assets = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ("href", "src") and value:
                self.assets.append(value)
            if key == "id" and value:
                self.ids.add(value)


def validate(directory, revision):
    expected = {*PAGES.values(), *ASSETS, "style.css", "revision.json"}
    actual = {str(p.relative_to(directory)) for p in directory.rglob("*") if p.is_file()}
    if actual != expected:
        raise ValueError(f"Unexpected inventory: missing {expected - actual}, extra {actual - expected}")
    if any((directory / name).is_symlink() for name in expected):
        raise ValueError("Symlinks are not public files")
    if json.loads((directory / "revision.json").read_text()) != {"revision": revision}:
        raise ValueError("Source revision mismatch")
    if not (directory / "style.css").read_text().strip():
        raise ValueError("Empty stylesheet")
    pages = {}
    for name in PAGES.values():
        parser = Links()
        parser.feed((directory / name).read_text())
        pages[name] = parser
    for name, parser in pages.items():
        for asset in parser.assets:
            url = urlsplit(asset)
            if url.scheme or url.netloc:
                raise ValueError(f"Unexpected external link: {asset}")
            target = url.path.removeprefix("./") or name
            if target not in expected or (url.fragment and (target not in pages or url.fragment not in pages[target].ids)):
                raise ValueError(f"Invalid asset: {asset} in {name}")
        if "./style.css" not in parser.assets:
            raise ValueError("Missing stylesheet reference")


def build(source, output, revision):
    import markdown
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", revision):
        raise ValueError("Expected full commit ID")
    for name in [*PAGES, *ASSETS, "site/style.css"]:
        if not (source / name).is_file() or (source / name).is_symlink():
            raise ValueError(f"Missing or unsafe source: {name}")
    output.mkdir(parents=True, exist_ok=False)
    for name, destination in PAGES.items():
        content = (source / name).read_text()
        for original, replacement in PAGES.items():
            content = content.replace("](" + original, "](" + replacement)
        body = markdown.markdown(content, extensions=["tables", "fenced_code", "toc"], output_format="html")
        # Keep diagram labels readable on narrow screens. The region can be
        # scrolled with a keyboard and the original SVG can be opened directly.
        def diagram_region(match):
            image = match.group(1)
            source = re.search(r'src="([^"]+)"', image).group(1)
            return ('<div class="diagram-scroll" tabindex="0" role="region" aria-label="Scrollable relationship diagram">'
                    + image + '</div><p class="diagram-help">Scroll to view the full diagram on small screens. '
                    + '<a href="' + source + '">Open full-size diagram</a></p>')
        body = re.sub(r'<p>(<img [^>]+>)</p>', diagram_region, body)
        html = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width, initial-scale=1">'
                '<title>ASXP</title><link rel="stylesheet" href="./style.css"></head>'
                '<body><main>' + body + '</main></body></html>')
        (output / destination).write_text(html)
    for name in ASSETS:
        (output / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / name, output / name)
    shutil.copyfile(source / "site/style.css", output / "style.css")
    (output / "revision.json").write_text(json.dumps({"revision": revision}) + "\n")
    validate(output, revision)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--source", type=Path, default=ROOT)
    cli.add_argument("--output", type=Path, required=True)
    cli.add_argument("--revision", required=True)
    args = cli.parse_args()
    build(args.source, args.output, args.revision)
