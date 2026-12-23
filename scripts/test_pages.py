from html import unescape
import re
import json
from pathlib import Path
import tempfile
from html import unescape
import unittest

from build_pages import ALIASES, PUBLIC_ROOT, REDIRECTS, ISSUES, ROOT, PAGES, build, validate
from clauses import TOPICS, LEGACY

REVISION = "a" * 40


class PagesTests(unittest.TestCase):
    def test_authority_pair_contrasts(self):
        rows = [line for line in (ROOT / "consistency.md").read_text().splitlines() if line.startswith("| ") and "/ Authority |" in line]
        self.assertEqual(len(rows), 5)
        tool = next(row for row in rows if row.startswith("| Tool / Authority |"))
        self.assertIn("Operation vs decision right", tool)
        self.assertIn("tool defines the recording operation", tool)
        self.assertIn("separate access to attempt it", tool)
        self.assertIn("Access grants no authority to approve publication", tool)
        expected = {"Role / Authority": "Responsibility for an outcome confers no decision right.", "Agent / Authority": "Declaring an agent supplies no grant for that agent.", "Skill / Authority": "Source-analysis expertise cannot establish authority to approve publication.", "Tool / Authority": "The tool defines the recording operation. An agent needs separate access to attempt it. Access grants no authority to approve publication.", "Procedure / Authority": "A completed review does not prove the approver was authorized."}
        for pair, result in expected.items():
            row = next(row for row in rows if row.startswith("| " + pair + " |"))
            self.assertIn(result, row)
        self.assertEqual(sum("/ Authority |" in row for row in rows), 5)

    def test_footer_and_public_notices(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            for page in sorted(output.glob("*.html")):
                footer = page.read_text().split("<footer>")[1].split("</footer>")[0]
                self.assertIn('href="./notice.html">© 2026 Alan Eduardo', footer, page.name)
                self.assertIn('href="./license.html">Apache License 2.0', footer)
                self.assertIn('href="./privacy.html">Privacy', footer)
                self.assertIn('href="./protocol.html#status-and-limits"', footer)
                self.assertIn('href="https://github.com/agentic-sxp/agentic-sxp/commits/main/"', footer)
            for name in ("NOTICE", "LICENSE"):
                page = (output / (name.lower() + ".html")).read_text()
                content = page.split('</h1>', 1)[1].split('<p class="return-top"', 1)[0]
                rendered = re.sub(r"<[^>]+>", "", content)
                normalize = lambda value: re.sub(r"\s+", " ", unescape(value)).strip()
                self.assertEqual(normalize(rendered), normalize((ROOT / name).read_text()))
                self.assertNotIn("<pre", content)
            privacy = (output / "privacy.html").read_text()
            self.assertIn("IP address", privacy)
            self.assertIn("GitHub General Privacy Statement", privacy)

    def test_public_routes(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            self.assertEqual(ALIASES, {"proposal.html": "protocol.html", "consistency.html": "examples.html"})
            for page in output.glob("*.html"):
                html = page.read_text()
                primary = ALIASES.get(page.name, page.name)
                url = PUBLIC_ROOT + ("" if primary == "index.html" else primary)
                self.assertIn(f'<link rel="canonical" href="{url}">', html)
                self.assertIn(f'<meta property="og:url" content="{url}">', html)
                for old in ALIASES:
                    self.assertNotIn(old, html)
                for anchor, target in REDIRECTS.get(primary, {}).items():
                    self.assertIn(f'id="{anchor}" href="{target}"', html)
                if page.name in ALIASES:
                    self.assertEqual(html.split("<body")[1], (output / primary).read_text().split("<body")[1])
                    self.assertIn("location.search + location.hash", html)

    def test_build_and_inventory(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            self.assertEqual(json.loads((output / "revision.json").read_text())["revision"], REVISION)
            (output / "private.txt").write_text("test fixture")
            with self.assertRaises(ValueError):
                validate(output, REVISION)

    def test_navigation_and_example_structure(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            index = (output / "index.html").read_text()
            report = (output / "examples.html").read_text()
            self.assertIn('class="section-index"', index)
            self.assertIn('href="role.html#role-grammar"', index)
            self.assertIn('id="the-protocol-in-one-view"', index)
            self.assertIn('href="#clause-directory"', (output / 'specification.html').read_text())
            self.assertEqual(sum(page.read_text().count('<figure class="map')
                                 for page in output.glob('*.html') if page.name not in ALIASES), 8)
            self.assertIn('2.3 Constraints', (output / 'role.html').read_text())
            self.assertIn('>Protocol overview</a>', index)
            self.assertIn('<h1 id="question">Agentic Specification Exchange Protocol (ASXP)', index)
            self.assertIn('class="home-name">Agentic Specification Exchange Protocol', index)
            self.assertIn("setAttribute('aria-current', 'location')", index)
            self.assertIn("const linksById = new Map", index)
            self.assertIn('href="./index.html"', report)
            self.assertIn('<section class="worked-example">', report)
            self.assertIn('</section><h2 id="interaction-cases">', report)
            self.assertIn('href="#content">Skip to content</a>', index)
            self.assertIn('href="#top">Return to top', index)

    def test_proposal_and_local_destinations(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            for name in ("index.html", "examples.html", "protocol.html"):
                html = (output / name).read_text()
                self.assertIn('href="./protocol.html"', html)
                self.assertIn('href="#content">Skip to content', html)
            proposal = output / "protocol.html"
            for entry in ("index.html", "protocol.html"):
                self.assertIn("Agentic Specification Exchange Protocol", (output / entry).read_text())
            html = proposal.read_text()
            self.assertIn('<h1 id="protocol"><span id="proposal">Protocol overview</span></h1>', html)
            self.assertIn('href="authority.html#authority"', html)
            self.assertIn(f'href="{ISSUES}"', html)
            self.assertIn('agent h1 may-decide', (output / "examples.html").read_text())
            for entry in ("index.html", "protocol.html"):
                body = (output / entry).read_text().split("<body")[1].split("</main>")[0]
                self.assertEqual(body.count("<h1 "), 1)
                self.assertNotRegex(body, r"Finch|museum|Mira|<pre>|Split desk|>Proposal<|common language")
            proposal.write_text(html.replace("#authority", "#unknown-section"))
            with self.assertRaisesRegex(ValueError, "Invalid asset"):
                validate(output, REVISION)

    def test_model_and_text_alternative(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            for page in output.glob("*.html"):
                self.assertIn('href="./model.html"', page.read_text())
            model = (output / "model.html").read_text()
            self.assertIn('<h1 id="conceptual-model">Conceptual model</h1>', model)
            self.assertIn('aria-describedby="relationships-in-words"', model)
            self.assertIn('id="relationships-in-words"', model)
            self.assertIn('href="enabling-skill.html#enabling-skill"', model)

    def test_specification(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            index = (output / "specification.html").read_text()
            titles = set()
            for topic in ("conventions", "role", "agent", "skill", "tool", "procedure",
                          "authority", "enabling-skill", "interpretation"):
                page = (output / f"{topic}.html").read_text()
                self.assertIn(f'href="{topic}.html#', index)
                self.assertIn('href="./specification.html" aria-current="location"', page)
                titles.add(page.split("<title>")[1].split("</title>")[0])
            self.assertEqual(len(titles), 9)

    def test_corrupted_specification(self):
        for fault in ("missing", "duplicate", "bad path", "extra"):
            with self.subTest(fault=fault), tempfile.TemporaryDirectory() as tmp:
                output = Path(tmp) / "site"
                build(ROOT, output, REVISION)
                page = output / "authority.html"
                if fault == "missing":
                    page.unlink()
                elif fault == "extra":
                    (output / "other.html").write_text("extra")
                elif fault == "duplicate":
                    page.write_text(page.read_text() + '<p id="authority-grammar"></p>')
                else:
                    page.write_text(page.read_text().replace('tool.html#tool-grammar', '../tool.html#tool-grammar'))
                with self.assertRaises(ValueError):
                    validate(output, REVISION)

    def test_worked_examples(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            for page in output.glob("*.html"):
                self.assertIn('>Worked examples</a>', page.read_text())
            report = (output / "examples.html").read_text()
            integrated = report.split('id="integrated-consistency-report"', 1)[1].split('id="change-the-policy"', 1)[0]
            expected_rules = {
                "role.html#role-grammar", "agent.html#agent-grammar", "skill.html#skill-grammar",
                "tool.html#tool-grammar", "procedure.html#procedure-grammar",
                "authority.html#authority-grammar", "enabling-skill.html#enabling-skill-grammar",
            }
            linked_rules = set(re.findall(r'href="([a-z-]+\.html#[a-z-]+-grammar)"', integrated))
            self.assertEqual(linked_rules, expected_rules)
            self.assertIn('<h1 id="worked-examples">Worked examples</h1>', report)
            self.assertIn('id="integrated-consistency-report"', report)
            self.assertIn('href="authority.html#authority-grammar"', report)
            self.assertIn('href="enabling-skill.html#enabling-skill-grammar"', report)
            self.assertIn('id="change-the-policy"', report)
            self.assertIn('<h2 id="viewing-and-recording-in-one-console">Viewing and recording in one console</h2>', report)
            self.assertIn('href="#viewing-and-recording-in-one-console"', report)
            self.assertLess(report.index('id="viewing-and-recording-in-one-console"'), report.index('<figure class="map">'))
            self.assertIn('href="tool.html#tool-grammar"', report)
            example = unescape(report.split('id="viewing-and-recording-in-one-console"', 1)[1].split('<h2', 1)[0])
            self.assertNotIn('<pre', example)
            self.assertIn('tool view-decision operation "view decision" input "payroll entry ID" result "manager decision"', example)
            self.assertIn('tool record-decision operation "record a supplied decision" input "payroll entry ID and manager decision" result "receipt"', example)
            self.assertIn('No access declaration names this tool, so the clerk’s access to it is unknown.', example)
            self.assertIn('agent clerk has-no-access record-decision', example)
            self.assertIn('agent clerk has-access record-decision', example)
            self.assertEqual(example.count('<ol>'), 1)
            self.assertEqual(example.count('<li>'), 6)
            self.assertIn('<strong>View only.</strong>', example)
            self.assertIn('<strong>Recording operation added.</strong>', example)
            self.assertIn('<strong>Access granted.</strong>', example)
            self.assertIn('href="tool.html#tool-grammar"', example)
            self.assertIn('href="examples.html#viewing-and-recording-in-one-console"', (output / "tool.html").read_text())

    def test_missing_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            (output / "index.html").unlink()
            with self.assertRaises(ValueError):
                validate(output, REVISION)

    def test_broken_asset(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            page = output / "index.html"
            page.write_text(page.read_text().replace("./style.css", "./missing.css"))
            with self.assertRaises(ValueError):
                validate(output, REVISION)

    def test_empty_stylesheet(self):
        for content in ("", "  \n\t"):
            with self.subTest(content=repr(content)), tempfile.TemporaryDirectory() as tmp:
                output = Path(tmp) / "site"
                build(ROOT, output, REVISION)
                (output / "style.css").write_text(content)
                with self.assertRaises(ValueError):
                    validate(output, REVISION)

    def test_contribution_route(self):
        anchor = "#contributing-to-the-specification"
        self.assertIn("](CONTRIBUTING.md)", (ROOT / "README.md").read_text())
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            home = (output / "index.html").read_text()
            self.assertIn('href="./contribute.html">Contribute</a>', home)
            page = (output / "contribute.html").read_text()
            self.assertIn('<h1 id="contribute">Contribute</h1>', page)
            self.assertIn('href="specification.html#clause-directory"', page)
            self.assertIn('href="examples.html#procedure-example"', page)
            for url in (ISSUES, ISSUES + "/new", "https://github.com/agentic-sxp/agentic-sxp/fork",
                        "https://github.com/agentic-sxp/agentic-sxp/compare"):
                self.assertIn(f'href="{url}"', page)
            self.assertNotIn("YOUR-USER:clarify-clause", page)
            self.assertIn("YOUR-USER", page)
            self.assertIn("git remote add upstream", page)
            guide = (output / "protocol.html").read_text().split(f'id="{anchor[1:]}"', 1)[1]
            self.assertIn('href="./contribute.html"', guide)
            for rendered in output.glob("*.html"):
                if rendered.name not in ALIASES:
                    html = rendered.read_text()
                    nav = re.search(r'<nav aria-label="Guide">(.*?)</nav>', html).group(1)
                    self.assertEqual(nav.count('href="./contribute.html"'), 1, rendered.name)
                    if rendered.name == "contribute.html":
                        self.assertIn('href="./contribute.html" aria-current="page">Contribute</a>', nav)
            page = output / "contribute.html"
            page.write_text(page.read_text().replace(f'href="{ISSUES}"', 'href="https://example.com/"'))
            with self.assertRaisesRegex(ValueError, "Unexpected external link"):
                validate(output, REVISION)

    def test_repository_links(self):
        readme = (ROOT / "README.md").read_text()
        for source in ("CONTRIBUTING.md", "proposal.md", "model.md", "specification.md", "conventions.md", "interpretation.md", "consistency.md"):
            self.assertRegex(readme, rf"\[[^]]+\]\({re.escape(source)}\)", source)
        self.assertIn("/protocol.html#protocol", readme)
        self.assertNotRegex(readme, re.escape(PUBLIC_ROOT) + r"#(?:role|agent|skill|tool|procedure|authority|enabling-skill)")
        expected = {
            "role": ("Worked role declaration", "Role and assignment errors"),
            "procedure": ("Worked procedure declaration", "Procedure order errors"),
            "agent": ("Worked agent assignment", "Unresolved agent assignments"),
            "skill": ("Worked skill declarations", "Invalid skill claims"),
            "tool": ("Worked tool access declarations", "Invalid tool access claims"),
            "authority": ("Worked authority declarations", "Authority scope and conflict errors"),
            "enabling-skill": ("Worked enabling-skill reference", "Enabling-skill errors and denied claims"),
        }
        direct_routes = {
            "README.md": ("index.html", ("interpretation.html#diagnosis", "interpretation.html#scope")),
            "proposal.md": ("protocol.html", ("interpretation.html#scope", "examples.html#change-the-policy")),
            "consistency.md": ("examples.html", tuple(f"{topic}.html#{topic}-grammar" for topic in expected)),
        }
        extra_routes = {
            "conventions.md": ("identifier-syntax",),
            "model.md": ("assignment-variants", "access-variants", "procedure-variants", "authority-variants", "relationship-baseline"),
            "specification.md": ("declaration-reference",),
            "interpretation.md": ("access-diagnostics", "approval-diagnostics", "loan-scope"),
        }
        readme = (ROOT / "README.md").read_text()
        consistency = (ROOT / "consistency.md").read_text()
        integrated_source = consistency.split("### Eligibility under Policy R", 1)[1].split("### Alternative eligibility rule", 1)[0]
        for topic in expected:
            self.assertIn(f"{topic}.html#{topic}-grammar", integrated_source)
        self.assertEqual(len(re.findall(r"\]\([^)]*\.html#[^)]*-grammar\)", integrated_source)), 9)
        labels = []
        for topic, pair in expected.items():
            for kind, label in zip(("example", "errors"), pair):
                target = f"https://agentic-sxp.github.io/agentic-sxp/examples.html#{topic}-{kind}"
                self.assertEqual(readme.count(f"[{label}]({target})"), 1)
                labels.append(label)
        self.assertEqual(len(labels), len(set(labels)))
        self.assertIn("[Worked examples](consistency.md)", readme.split("## ", 1)[0])
        for source_name, (_, routes) in direct_routes.items():
            source = (ROOT / source_name).read_text()
            for route in routes:
                self.assertIn(f"(https://agentic-sxp.github.io/agentic-sxp/{route})", source, (source_name, route))
        for filename, anchors in extra_routes.items():
            source = (ROOT / filename).read_text()
            for anchor in anchors:
                self.assertIn(f"(https://agentic-sxp.github.io/agentic-sxp/examples.html#{anchor})", source, (filename, anchor))
        allowed_examples = {f"https://agentic-sxp.github.io/agentic-sxp/examples.html#{topic}-{kind}"
                            for topic, pair in expected.items() for kind in ("example", "errors")}
        allowed_direct = {(source_name, f"https://agentic-sxp.github.io/agentic-sxp/{route}")
                          for source_name, (_, routes) in direct_routes.items() for route in routes}
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            for topic, pair in expected.items():
                chapter = (output / f"{topic}.html").read_text()
                for kind, label in zip(("example", "errors"), pair):
                    self.assertIn(f'href="examples.html#{topic}-{kind}">{label}</a>', chapter)
                    self.assertIn(f'id="{topic}-{kind}"', (output / "examples.html").read_text())
            self.assertIn('href="examples.html#procedure-example"', (output / "contribute.html").read_text())
            self.assertIn('id="desk-policy"', (output / "examples.html").read_text())
            for source_name, (page_name, routes) in direct_routes.items():
                rendered = (output / page_name).read_text()
                for route in routes:
                    self.assertIn(f'href="{route}"', rendered, (source_name, route))
            for filename, anchors in extra_routes.items():
                rendered = (output / filename.replace(".md", ".html")).read_text()
                for anchor in anchors:
                    self.assertIn(f'href="examples.html#{anchor}"', rendered, (filename, anchor))
                    self.assertIn(f'id="{anchor}"', (output / "examples.html").read_text(), anchor)
        for page in ROOT.glob("*.md"):
            for path, anchor in re.findall(r"\]\(([^)#]*)(?:#([^)]*))?\)", page.read_text()):
                if page.name == "README.md" and f"{path}#{anchor}" in allowed_examples:
                    continue
                if (page.name, f"{path}#{anchor}") in allowed_direct:
                    continue
                if page.name in extra_routes and path == "https://agentic-sxp.github.io/agentic-sxp/examples.html":
                    self.assertIn(anchor, extra_routes[page.name], (page.name, anchor))
                    continue
                if page.name == "consistency.md" and path == "https://agentic-sxp.github.io/agentic-sxp/examples.html" and not anchor:
                    continue
                if path == "https://agentic-sxp.github.io/agentic-sxp/examples.html":
                    examples = (ROOT / "consistency.md").read_text()
                    headings = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in re.findall(r"^#+ (.*)$", examples, re.M)}
                    headings.update(re.findall(r'<a name="([\w-]+)"', examples))
                    self.assertIn(anchor, headings | {"desk-policy"}, (page, anchor, "missing generated examples target"))
                    if page.name == "CONTRIBUTING.md":
                        self.assertEqual(anchor, "procedure-example")
                        self.assertIn('<a name="procedure-example"></a>', (ROOT / "consistency.md").read_text())
                    continue
                if path in {ISSUES, ISSUES + "/new", "https://github.com/agentic-sxp/agentic-sxp/fork",
                            "https://github.com/agentic-sxp/agentic-sxp/compare",
                            "https://agentic-sxp.github.io/agentic-sxp/",
                            "https://agentic-sxp.github.io/agentic-sxp/privacy.html"}:
                    continue
                if path.startswith(PUBLIC_ROOT):
                    route = path.removeprefix(PUBLIC_ROOT)
                    route = route or "index.html"
                    page_sources = {"index.html": "README.md"}
                    page_sources.update({page: source for source, page in PAGES.items()})
                    page_sources.update({f"{topic}.html": "README.md" for topic in TOPICS})
                    self.assertIn(route, page_sources, (page, path))
                    source_text = (ROOT / page_sources[route]).read_text()
                    self.assertTrue(anchor, (page, path, "public reader route requires fragment"))
                    if route == "index.html":
                        from clauses import LEGACY
                        self.assertIn(anchor, LEGACY, (page, path, "unknown landing fragment"))
                    elif route in {f"{topic}.html" for topic in TOPICS}:
                        self.assertIn(anchor, {route[:-5], route[:-5] + "-grammar"}, (page, path, "unknown chapter anchor"))
                    else:
                        ids = set(re.findall(r'<a name="([\w-]+)"', source_text))
                        ids.update(re.findall(r"\{#([\w-]+)\}", source_text))
                        ids.update(re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-") for heading in re.findall(r"^#+ (.*)$", source_text, re.M))
                        self.assertIn(anchor, ids, (page, path, "missing source anchor"))
                    continue
                target = ROOT / path if path else page
                self.assertTrue(target.is_file(), (page, path))
                if anchor:
                    text = target.read_text()
                    headings = re.findall(r"^#+ (.*)$", text, re.M)
                    names = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                    names.update(re.findall(r'<a name="([^"]+)"', text))
                    self.assertIn(anchor, names, (page, path))

    def test_contribution_example_route_maps_to_live_pages(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            content = (output / "contribute.html").read_text()
            self.assertIn('href="examples.html#procedure-example"', content)
            self.assertNotIn('href="https://agentic-sxp.github.io/agentic-sxp/examples.html#procedure-example"', content)
            source = (ROOT / "CONTRIBUTING.md").read_text()
            self.assertIn('(https://agentic-sxp.github.io/agentic-sxp/examples.html#procedure-example)', source)

    def test_declaration_source_unchanged(self):
        from html import unescape
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            pages = "".join(p.read_text() for p in output.glob("*.html") if p.name not in ALIASES)
            snippets = [unescape(re.sub("<[^>]+>", "", code))
                        for code in re.findall(r"<pre><code[^>]*>(.*?)</code></pre>", pages, re.S)]
            for name in ("README.md", "consistency.md"):
                for source in re.findall(r"```(?:text|ebnf)\n(.*?)```", (ROOT / name).read_text(), re.S):
                    self.assertIn(source, snippets)

    def test_examples_declaration_lists_render_as_exact_source_and_reject_malformed(self):
        from build_pages import restore_declaration_blocks
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            source = (ROOT / "consistency.md").read_text()
            expected = re.findall(r"<!-- declarations -->\n((?:- `[^`\n]*`\n)+)", source)
            self.assertEqual(len(expected), 22)
            page = (output / "examples.html").read_text()
            rendered = [unescape(re.sub(r"</?span[^>]*>", "", value)) for value in re.findall(r"<pre><code class=\"language-text\">(.*?)</code></pre>", page, re.S)]
            for block in expected:
                payload = "".join(re.fullmatch(r"- `(.*)`\n", line).group(1) + "\n" for line in block.splitlines(keepends=True))
                self.assertIn(payload, rendered)
            self.assertNotIn("On a small screen,", page)
        with self.assertRaises(ValueError):
            restore_declaration_blocks("<!-- declarations -->\n- `good`\n- malformed\n")
        with self.assertRaises(ValueError):
            restore_declaration_blocks("<!-- declarations -->\n- `unterminated\n")
        with self.assertRaises(ValueError):
            restore_declaration_blocks("<!-- declarations -->\nnot a bullet\n")
        with self.assertRaises(ValueError):
            restore_declaration_blocks("<!-- declarations -->\n- `good`\nnot a bullet\n")

    def test_case_boundaries(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            from clauses import CLAUSES, MOVED
            report = (output / "examples.html").read_text()
            self.assertEqual(report.count('<figure class="map policy-map">'), 1)
            self.assertEqual(report.count('<figure class="map">'), 7)
            self.assertEqual(report.count('href="diagrams/integrated.svg"'), 1)
            self.assertEqual(report.count('<figure class="map'), 8)
            self.assertEqual(report[report.index('class="map policy-map"'):report.index('</figure>', report.index('class="map policy-map"'))].count('href="diagrams/integrated.svg"'), 1)
            start = report.index('class="map policy-map"')
            end = report.index('</figure>', start)
            policy_map = report[start:end]
            self.assertNotIn('<img', policy_map)
            self.assertIn('Agent a2', policy_map)
            self.assertIn('article-proposal', policy_map)
            self.assertIn('editorial review', policy_map)
            self.assertIn('Agent a1', policy_map)
            self.assertIn('release-approval', policy_map)
            self.assertIn('approval-review', policy_map)
            self.assertIn('check-source', policy_map)
            self.assertIn('record-decision', policy_map)
            self.assertEqual(policy_map.count('class="map-track"'), 2)
            self.assertEqual(policy_map.count('class="map-procedure"'), 1)
            self.assertEqual(MOVED["conventions.html"]["examples"],
                             "examples.html#declaration-reference")
            group = report.split('id="declaration-reference"', 1)[1].split('<h3', 1)[0]
            self.assertIn('Groups are independent', group)
            authority = (output / "authority.html").read_text()
            self.assertIn('9.1 Declaration validity', authority)
            self.assertIn('<span class="literal">&quot;may-decide&quot;</span>', authority)
            for name in (*CLAUSES, "specification.html"):
                html = (output / name).read_text().split("<script>")[0]
                self.assertNotRegex(re.sub(r'(?:id|href)="[^"]*"', "", html), r'Finch|Split desk|Mira|museum|language-text|class="map"|[?]</h')
                self.assertIn('href="examples.html#', html)
                for old_id, target in MOVED[name].items():
                    self.assertIn(f'id="{old_id}" href="{target}"', html)
                    self.assertIn(f'id="{target.split("#")[1]}"', report)
            model = (output / "model.html").read_text().split("<script>")[0]
            self.assertIn("Agentic Specification Exchange Protocol", model)
            for residue in ("Release desk", "Finch", "Mira", "museum", "<pre>", "?"):
                self.assertNotIn(residue, re.sub(r'(?:id|href)="[^"]*"', "", model))
            self.assertEqual(model.count("<div><b>"), 9)
            self.assertIn("examples.html#assignment-variants", model)
            pages = "".join(p.read_text() for p in output.glob("*.html") if p.name not in ALIASES)
            self.assertEqual(pages.count("Discussion draft"), 1)
            self.assertIn("Discussion draft", (output / "protocol.html").read_text())
            self.assertIn('id="relationship-baseline"', (output / "examples.html").read_text())
            report = (output / "examples.html").read_text()
            self.assertIn('id="desk-policy"', report)
            for name in ("examples.html", "consistency.html"):
                page = (output / name).read_text()
                self.assertEqual(page.count('id="desk-policy"'), 1)
                self.assertIn('Original assignments:', page)
                no_script = re.search(r'<noscript>(.*?)</noscript>', page, re.S)
                self.assertIsNotNone(no_script)
                self.assertIn('href="#interaction-cases"', no_script.group(1))
            for phrase in ("Original assignments", "Both have source-analysis expertise",
                           "a2’s access and authority are unknown", "release-approval",
                           "approval-recorder", "Eligibility does not prove execution"):
                self.assertIn(phrase, report)
            self.assertIn('href="#desk-policy"', report)
            self.assertNotIn("Portfolio task", report)

    def test_examples_are_isolated_and_use_consistent_identifiers(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            build(ROOT, output, REVISION)
            for path in output.glob("*.html"):
                body = path.read_text().split("<script>")[0]
                text = re.sub("<[^>]+>", "", re.sub("<pre>.*?</pre>", "", body, flags=re.S))
                self.assertNotRegex(text, r"\b(Mira|Jules|Finch|Kim|Lee|Ana)\b|\?")
                if path.name not in ("examples.html", "consistency.html"):
                    self.assertNotIn('class="language-text"', body)
                    self.assertNotRegex(text, r"\b(a1|a2|s2|Policy R|Policy S)\b")
            report = (output / "examples.html").read_text()
            self.assertIn('id="minimal-assignment"', report)
            self.assertIn("Neither statement grants dispatch rights.", report)
            for identifier in ("a1", "s2"):
                self.assertIn(f"agent {identifier} can-apply editing", report)
            self.assertIn('agent s2 kind software', report)
            self.assertIn('agent a2 kind human', (output / "integrated-declaration.txt").read_text())
            for image in (output / "diagrams").glob("*.svg"):
                self.assertNotRegex(image.read_text(), r"(?i)\b(mira|jules|finch|kim)\b")


    def test_release_gate(self):
        workflow = (ROOT / ".github/workflows/pages.yml").read_text()
        jobs = workflow.split("jobs:\n", 1)[1]
        build_job = jobs.split("  build:\n", 1)[1].split("  deploy:\n", 1)[0]
        deploy_job = jobs.split("  deploy:\n", 1)[1]
        condition = next(line.strip()[4:] for line in build_job.splitlines() if line.strip().startswith("if: "))
        match = re.fullmatch(r"github.ref == '([^']+)'", condition)
        self.assertIsNotNone(match)
        self.assertEqual(match.group(1), "refs/heads/main")
        self.assertNotEqual(match.group(1), "refs/heads/topic")
        self.assertIn("if: github.ref == 'refs/heads/main'", deploy_job)
        self.assertIn("pages: write", deploy_job)
        self.assertIn("id-token: write", deploy_job)


if __name__ == "__main__":
    unittest.main()
