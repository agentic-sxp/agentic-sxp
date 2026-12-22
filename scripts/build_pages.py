"""Render and validate the reviewed public guide."""
import argparse
import json
from pathlib import Path
import re
import shutil
from html import escape
from html.parser import HTMLParser
from urllib.parse import urlsplit

from presentation import reflow
from clauses import CLAUSES, LEGACY, MOVED, TOPICS, split_guide, update_references

HISTORY = "https://github.com/agentic-sxp/agentic-sxp/commits/main/"
ISSUES = "https://github.com/agentic-sxp/agentic-sxp/issues"
CONTRIBUTION_LINKS = {
    ISSUES,
    ISSUES + "/new",
    "https://github.com/agentic-sxp/agentic-sxp/fork",
    "https://github.com/agentic-sxp/agentic-sxp/compare",
}
PUBLIC_ROOT = "https://agentic-sxp.github.io/agentic-sxp/"
LOCAL_ROUTES = {
    **{f"{topic}.html": {f"examples.html#{topic}-{kind}" for kind in ("example", "errors")} for topic in TOPICS},
    "conventions.html": {"examples.html#identifier-syntax"},
    "model.html": {f"examples.html#{anchor}" for anchor in ("assignment-variants", "access-variants", "procedure-variants", "authority-variants", "relationship-baseline")},
    "specification.html": {"examples.html#declaration-reference"},
    "interpretation.html": {f"examples.html#{anchor}" for anchor in ("access-diagnostics", "approval-diagnostics", "loan-scope")},
    "contribute.html": {"examples.html#procedure-example"},
    "index.html": {"interpretation.html#diagnosis", "interpretation.html#scope"},
    "protocol.html": {"interpretation.html#scope", "examples.html#change-the-policy"},
    "examples.html": {f"{topic}.html#{topic}-grammar" for topic in TOPICS},
}
LOCAL_ROUTES["enabling-skill.html"].add("interpretation.html#scope")
PRIVACY_REFERENCES = {
    "https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection",
    "https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement",
}
LEGAL = {"LICENSE": "license.html", "NOTICE": "notice.html"}
INFO_TITLES = {
    "license.html": "Apache License 2.0",
    "notice.html": "ASXP attribution",
    "privacy.html": "Privacy",
}
ALIASES = {"proposal.html": "protocol.html", "consistency.html": "examples.html"}
ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "site/privacy.md": "privacy.html",
    "CONTRIBUTING.md": "contribute.html",
    "README.md": "index.html",
    "proposal.md": "protocol.html",
    "model.md": "model.html",
    "specification.md": "specification.html",
    "conventions.md": "conventions.html",
    "interpretation.md": "interpretation.html",
    "consistency.md": "examples.html",
}
TITLES = {
    "index.html": "Protocol guide",
    "protocol.html": "Protocol overview",
    "model.html": "Conceptual model",
    "specification.html": "Specification",
    "examples.html": "Worked examples",
    "contribute.html": "Contribute",
}
REDIRECTS = {
    **MOVED,
    "index.html": LEGACY,
    "model.html": {
        "six-questions": "model.html#responsibility-and-assignment",
        "what-survives-a-handover": "examples.html#assignment-variants",
        "who-owes-the-report-now": "examples.html#assignment-variants",
        "can-finch-tell-a-quote-from-a-certificate": "examples.html#museum",
        "how-does-finch-get-the-documents": "examples.html#museum",
        "what-would-count-as-finishing": "examples.html#procedure-variants",
        "who-can-say-yes-to-the-loan": "examples.html#a-painting-goes-on-loan",
        "try-changing-the-job": "examples.html#assignment-variants",
        "a-release-review": "examples.html#relationship-baseline",
        "change-one-fact": "examples.html#assignment-variants",
        "what-would-settle-the-handover": "examples.html#authority-variants",
    },
    "protocol.html": {
        key: "examples.html#" + key for key in (
            "a-painting-goes-on-loan", "the-handover-test",
            "what-changes-with-access", "challenge-a-clause",
        )
    },
}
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
                if value in self.ids:
                    raise ValueError(f"Duplicate target: {value}")
                self.ids.add(value)


def render_policy_map(markup):
    groups = re.findall(r'<h3[^>]*>(.*?)</h3>\s*<ul>(.*?)</ul>', markup, re.S)
    if len(groups) != 3:
        raise ValueError("Policy R map requires two agent tracks and one procedure")
    cards = []
    for heading, items in groups:
        rows = re.sub(r'<li><strong>(.*?):</strong> (.*?)</li>', r'<li><b>\1:</b> <span>\2</span></li>', items)
        css = "map-procedure" if "Policy R" in heading else "map-track"
        cards.append(f'<section class="{css}"><h3>{heading}</h3><ul>{rows}</ul></section>')
    return ('<figure class="map policy-map"><figcaption>Policy R relationships. Each role owns an outcome. Policy R separately links a procedure.</figcaption>'
            '<section class="map-agents">' + ''.join(cards[:2]) + '</section>' + cards[2] + '<a href="diagrams/integrated.svg">Open original vector diagram</a></figure>')


def restore_declaration_blocks(content):
    """Restore marked inline-code lists as literal blocks; reject malformed lists."""
    lines = content.splitlines(keepends=True)
    output = []
    i = 0
    while i < len(lines):
        if lines[i].rstrip("\r\n") != "<!-- declarations -->":
            output.append(lines[i])
            i += 1
            continue
        i += 1
        declarations = []
        while i < len(lines) and lines[i].strip():
            line = lines[i].rstrip("\r\n")
            match = re.fullmatch(r'- `([^`\n]*)`', line)
            if not match:
                raise ValueError("malformed declarations block: expected a single inline-code bullet")
            declarations.append(match.group(1))
            i += 1
        if not declarations:
            raise ValueError("malformed declarations block: expected at least one declaration")
        output.append("```text\n" + "".join(item + "\n" for item in declarations) + "```\n")
    return "".join(output)


def canonical_url(page):
    return PUBLIC_ROOT + ("" if page == "index.html" else page)


def publish_pages(output, pages):
    # Derive fallback link labels from the same headings as the destination.
    for name, html in pages.items():
        links = []
        for old_id, target in REDIRECTS.get(name, {}).items():
            page, anchor = target.split("#")
            heading = re.search(rf'<h[1-3] id="{re.escape(anchor)}">(.*?)</h[1-3]>', pages[page])
            if not heading:
                raise ValueError(f"Missing destination heading: {target}")
            label = re.sub("<[^>]+>", "", heading[1]).removeprefix("Policy S ")
            title = CLAUSES.get(page) or TITLES[page]
            links.append(f'<a class="moved" id="{old_id}" href="{target}">Continue to {title} · {label}</a>')
        fallback = "<noscript>" + "".join(links) + "</noscript>" if links else ""
        (output / name).write_text(html.replace("<!-- moved -->", fallback))
    for alias, primary in ALIASES.items():
        html = (output / primary).read_text()
        redirect = f'<script>location.replace("{primary}" + location.search + location.hash)</script>'
        (output / alias).write_text(html.replace("</head>", redirect + "</head>"))


def validate(directory, revision):
    expected = {*ALIASES, *TITLES, *INFO_TITLES, *CLAUSES, *ASSETS, "style.css", "revision.json"}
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
    for name in (*ALIASES, *TITLES, *INFO_TITLES, *CLAUSES):
        parser = Links()
        parser.feed((directory / name).read_text())
        pages[name] = parser
    for target in (url for aliases in REDIRECTS.values() for url in aliases.values()):
        page, anchor = target.split("#")
        if anchor not in pages[page].ids:
            raise ValueError(f"Lost destination: {target}")
    for name, parser in pages.items():
        if name in CLAUSES and "./specification.html" not in parser.assets:
            raise ValueError(f"Missing index link: {name}")
        for asset in parser.assets:
            url = urlsplit(asset)
            if asset in (HISTORY, canonical_url(ALIASES.get(name, name))) or asset in CONTRIBUTION_LINKS:
                continue
            if name == "privacy.html" and asset in PRIVACY_REFERENCES:
                continue
            if url.scheme or url.netloc:
                raise ValueError(f"Unexpected external link: {asset}")
            target = url.path.removeprefix("./") or name
            if (url.path and target in ALIASES) or target not in expected or (url.fragment and (target not in pages or url.fragment not in pages[target].ids)):
                raise ValueError(f"Invalid asset: {asset} in {name}")
        if "./style.css" not in parser.assets:
            raise ValueError("Missing stylesheet reference")


def build(source, output, revision):
    import markdown
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", revision):
        raise ValueError("Expected full commit ID")
    for name in [*PAGES, *LEGAL, *ASSETS, "site/style.css", "site/opening.html", "site/policy.html"]:
        if not (source / name).is_file() or (source / name).is_symlink():
            raise ValueError(f"Missing or unsafe source: {name}")
    output.mkdir(parents=True, exist_ok=False)
    documents = split_guide((source / "README.md").read_text())
    documents.update({page: (source / name).read_text() for name, page in PAGES.items()
                      if name != "README.md"})
    for filename, page in LEGAL.items():
        raw = (source / filename).read_text()
        blocks = []
        for paragraph in re.split(r"\n\s*\n", raw.strip()):
            text = " ".join(line.strip() for line in paragraph.splitlines())
            if filename == "LICENSE" and text.startswith("Apache License Version 2.0, January 2004"):
                blocks.append(escape(text))
            elif filename == "LICENSE" and text in {
                "TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION",
                "END OF TERMS AND CONDITIONS",
            }:
                blocks.append(f"## {escape(text)}")
            elif filename == "LICENSE" and (match := re.match(r"^(\d+\. [^.]+\.)\s*(.*)$", text)):
                heading, remainder = match.groups()
                blocks.append(f"## {escape(heading)}")
                if remainder:
                    blocks.append(escape(remainder))
            elif filename == "LICENSE" and text.startswith("APPENDIX:"):
                heading, _, remainder = text.partition(". ")
                blocks.append(f"## {escape(heading)}")
                if remainder:
                    blocks.append(escape(remainder))
            else:
                blocks.append(escape(text))
        documents[page] = "# " + INFO_TITLES[page] + "\n\n" + "\n\n".join(blocks)
    pages = {}
    for destination, content in documents.items():
        for route in LOCAL_ROUTES.get(destination, set()):
            content = content.replace("](" + PUBLIC_ROOT + route + ")", "](" + route + ")")
        def localize(match):
            route, fragment = match.group(1), match.group(2) or ""
            target = route or destination
            if target == destination:
                return "](" + fragment + ")"
            return "](" + target + fragment + ")"
        content = re.sub(r"\]\(" + re.escape(PUBLIC_ROOT) + r"((?:[\w-]+\.html))?(#[\w-]+)\)", localize, content)
        for original, replacement in PAGES.items():
            content = content.replace("](" + original, "](" + replacement)
        # Marked mobile declaration lists are source-friendly in GitHub Markdown;
        # restore exact fenced source in the published guide.
        if destination == "examples.html":
            content = restore_declaration_blocks(content)
            content = re.sub(r"<!-- repository-only -->.*?<!-- /repository-only -->\s*", "", content, flags=re.S)
        body = markdown.markdown(update_references(content), extensions=["attr_list", "tables", "fenced_code", "toc"], output_format="html")
        body = reflow(body)
        if destination == "examples.html":
            body = re.sub(r'<!-- map-facts-start -->(.*?)<!-- map-facts-end -->',
                          lambda m: render_policy_map(m.group(1)), body, flags=re.S)
            body = re.sub(r'<p><img[^>]*src="diagrams/integrated\.svg"[^>]*></p>', '', body)
            body = body.replace('<p><a href="diagrams/integrated.svg">Open the original vector diagram</a>.</p>', '')

        if destination == "protocol.html":
            body = body.replace('id="protocol">Protocol overview', 'id="protocol"><span id="proposal">Protocol overview</span>')
        if destination == "examples.html":
            body = body.replace("https://agentic-sxp.github.io/agentic-sxp/examples.html#desk-policy", "#desk-policy")
            body = body.replace("<!-- desk-policy -->", (source / "site/policy.html").read_text())
        # The masthead carries the guide identity; retain one title in the page.
        if destination == "index.html":
            body = re.sub(r'<h1[^>]*>.*?</h1>', '', body, count=1, flags=re.S)
        # Mark the integrated example as a distinct, navigable section.
        body = re.sub(r'(<h2 id="editorial-example">.*?</h2>)',
                      r'<section class="worked-example">\1', body, count=1)
        if destination == "examples.html":
            section_start = body.find('<section class="worked-example">')
            heading_end = body.find('</h2>', section_start)
            next_heading = body.find('<h2', heading_end + 5)
            if next_heading >= 0:
                body = body[:next_heading] + '</section>' + body[next_heading:]
            else:
                body += '</section>'
        if destination == "contribute.html":
            body = body.replace('href="https://agentic-sxp.github.io/agentic-sxp/"', 'href="./index.html"')
            body = body.replace('href="https://agentic-sxp.github.io/agentic-sxp/privacy.html"', 'href="./privacy.html"')
        body = body.replace('href="contribute.html"', 'href="./contribute.html"')
        # Build unambiguous navigation from rendered heading IDs and context.
        headings = re.findall(r'<h([23]) id="([^"]+)">(.*?)</h[23]>', body)
        links = []
        section = ""
        for level, anchor, markup in headings:
            if destination == "examples.html" and level == "3":
                continue
            label = re.sub(r'<[^>]+>', '', markup)
            if level == "2":
                section = label
            elif label == "Counterexamples":
                label = section + " counterexamples"
            links.append('<li class="level-' + level + '"><a href="#' + anchor + '">' + label + '</a></li>')
        sidebar = ('<nav class="section-index" aria-label="Page contents"><h2>On this page</h2>'
                   '<ul>' + ''.join(links) + '</ul></nav>') if links else ''
        opening = ''
        if destination == "index.html":
            opening = (source / "site/opening.html").read_text()
        home = '<a class="home-link" href="./index.html"><span class="home-acronym">ASXP</span><span class="home-name">Agentic Specification Exchange Protocol</span></a>'
        title = CLAUSES.get(destination) or INFO_TITLES.get(destination) or TITLES[destination]
        def current(page):
            if destination == page:
                return ' aria-current="page"'
            if destination in CLAUSES and page == "specification.html":
                return ' aria-current="location"'
            return ""

        navigation = ''.join(
            f'<a href="./{page}"' + current(page) + f'>{label}</a>'
            for page, label in TITLES.items() if page != "index.html"
        )
        mobile_index = '<details class="mobile-index"><summary>On this page</summary>' + sidebar + '</details>' if sidebar else ''
        category = "Specification" if destination in CLAUSES else ""
        lead = f'<p class="label">{category}</p>' if not opening else ''
        layout = "page-layout" if sidebar else "single"
        # Browsers do not send fragments to a server. Replace old entries in place.
        redirects = json.dumps(REDIRECTS.get(destination, {}))
        fragments = """<script>
        document.documentElement.classList.add('js');
        const moved = """ + redirects + """;
        function followFragment() {
          const key = location.hash.slice(1);
          if (Object.hasOwn(moved, key)) {
            const [page, fragment] = moved[key].split("#");
            location.replace(page + location.search + "#" + fragment);
            return;
          }
          const target = document.getElementById(key);
          if (target) {
            target.tabIndex = -1;
            target.focus({preventScroll: true});
            target.scrollIntoView();
          }
        }
        addEventListener("hashchange", followFragment);
        addEventListener("click", event => {
          const link = event.target.closest("a");
          if (link && link.href !== location.href && !event.defaultPrevented) {
            history.replaceState({originLink: Array.from(document.links).indexOf(link)}, "");
          }
        });
        addEventListener("pageshow", event => {
          const returning = event.persisted ||
            performance.getEntriesByType("navigation")[0]?.type === "back_forward";
          const link = document.links[history.state?.originLink];
          if (returning && link) {
            const menu = link.closest("details");
            if (menu) menu.open = true;
            link.focus();
          } else followFragment();
        });
        const sectionLinks = [...document.querySelectorAll('.section-index a')];
        const mobile = document.querySelector('.mobile-index');
        const summary = mobile?.querySelector('summary');
        const idOf = link => link.hash.slice(1);
        const linksById = new Map();
        sectionLinks.forEach(link => {
          const id = idOf(link);
          if (!linksById.has(id)) linksById.set(id, []);
          linksById.get(id).push(link);
        });
        const targets = [...linksById.keys()].map(id => [id, document.getElementById(id)]).filter(([,target]) => target);
        const setCurrent = id => {
          const selected = linksById.get(id) || [];
          const changed = !selected.some(link => link.hasAttribute('aria-current'));
          sectionLinks.forEach(link => {
            if (idOf(link) === id) link.setAttribute('aria-current', 'location');
            else link.removeAttribute('aria-current');
          });
          if (changed && summary) {
            summary.textContent = selected.length ? 'On this page · ' + selected[0].textContent : 'On this page';
          }
          selected.forEach(link => {
            const nav = link.closest('.section-index');
            if (!nav || nav.clientHeight === 0 || nav.scrollHeight <= nav.clientHeight) return;
            const itemBox = link.getBoundingClientRect();
            const paneBox = nav.getBoundingClientRect();
            if (itemBox.top < paneBox.top) nav.scrollTop -= paneBox.top - itemBox.top;
            else if (itemBox.bottom > paneBox.bottom) nav.scrollTop += itemBox.bottom - paneBox.bottom;
          });
        };
        if (sectionLinks.length) {
          let preserveClampedHash = false;
          let clampedLandingY = null;
          const activateHash = () => {
            const hashId = location.hash.slice(1);
            const target = document.getElementById(hashId);
            const bottomTolerance = parseFloat(getComputedStyle(document.documentElement).lineHeight) / 2;
            preserveClampedHash = linksById.has(hashId) && target &&
              scrollY + innerHeight >= document.documentElement.scrollHeight - bottomTolerance &&
              target.getBoundingClientRect().top >= (parseFloat(getComputedStyle(target).scrollMarginTop) || 0) - 2;
            clampedLandingY = preserveClampedHash ? scrollY : null;
            updateCurrent();
          };
          const updateCurrent = () => {
            const hashId = location.hash.slice(1);
            const hashTarget = document.getElementById(hashId);
            const margin = hashTarget ? parseFloat(getComputedStyle(hashTarget).scrollMarginTop) || 0 : 0;
            const hashTop = hashTarget?.getBoundingClientRect().top;
            const atHashLanding = Math.abs(hashTop - margin) <= 2;
            const bottomTolerance = parseFloat(getComputedStyle(document.documentElement).lineHeight) / 2;
            const bottomClamp = preserveClampedHash && scrollY + innerHeight >= document.documentElement.scrollHeight - bottomTolerance && hashTop >= margin - 2;
            if (linksById.has(hashId) && hashTarget && (atHashLanding || bottomClamp)) {
              setCurrent(hashId);
              return;
            }
            const edge = 5 * parseFloat(getComputedStyle(document.documentElement).fontSize) + 2;
            let current = targets.filter(([, target]) => target.getBoundingClientRect().top <= edge).at(-1);
            if (!current) {
              sectionLinks.forEach(link => link.removeAttribute('aria-current'));
              setCurrent('');
              return;
            }
            if (scrollY + innerHeight >= document.documentElement.scrollHeight - 2) current = targets.at(-1);
            if (current) setCurrent(current[0]);
          };
          addEventListener('scroll', () => {
            const bottomTolerance = parseFloat(getComputedStyle(document.documentElement).lineHeight) / 2;
            if (preserveClampedHash && clampedLandingY !== null && clampedLandingY - scrollY > bottomTolerance) {
              preserveClampedHash = false;
              clampedLandingY = null;
            }
            updateCurrent();
          }, {passive:true});
          addEventListener('hashchange', activateHash);
          addEventListener('resize', updateCurrent);
          requestAnimationFrame(updateCurrent);
          addEventListener('pageshow', activateHash);
          addEventListener('click', event => {
            const link = event.target.closest('a[href*="#"]');
            if (link && new URL(link.href).hash === location.hash) {
              requestAnimationFrame(() => {
                if (new URL(link.href).hash === location.hash) activateHash();
              });
            }
          });
          mobile?.addEventListener('toggle', updateCurrent);
          mobile?.querySelectorAll('a').forEach(link => link.addEventListener('click', () => { mobile.open=false; }));
        }
        </script>"""
        url = canonical_url(destination)
        page_title = f"{title} · Agentic Specification Exchange Protocol (ASXP)"
        description = f"{title} — ASXP documentation for specifying agent responsibilities, capabilities, procedures and decision rights."
        html = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width, initial-scale=1">'
                f'<title>{page_title}</title><meta name="description" content="{description}">'
                f'<link rel="canonical" href="{url}">'
                f'<meta property="og:url" content="{url}"><meta property="og:type" content="website">'
                f'<meta property="og:title" content="{page_title}"><meta property="og:description" content="{description}">'
                '<link rel="stylesheet" href="./style.css"></head>'
                '<body id="top"><a class="skip-link" href="#content">Skip to content</a>'
                '<header class="masthead">' + home + '<nav aria-label="Guide">' + navigation + '</nav></header>'
                + '<main id="content" tabindex="-1"><!-- moved -->' + opening + mobile_index +
                f'<div class="{layout}">' + sidebar + '<article>' + lead + body +
                '<p class="return-top"><a href="#top">Return to top ↑</a></p></article></div></main>'
                '<footer><a href="./notice.html">© 2026 Alan Eduardo · Attribution</a> '
                '<a href="./license.html">Apache License 2.0</a> '
                '<a href="./privacy.html">Privacy</a> '
                f'<a href="./protocol.html#status-and-limits">Status and limits</a> <a href="{HISTORY}">Source history on GitHub ↗</a></footer>' + fragments + '</body></html>')
        pages[destination] = html
    publish_pages(output, pages)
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
