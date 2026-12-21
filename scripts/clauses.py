"""Split the reviewed Markdown without copying the grammar into parallel sources."""
import re

# Preserve the original order of repeated Counterexamples fragments.
TOPICS = {
    "role": (2, "Role", "agent"),
    "procedure": (6, "Procedure", "skill"),
    "agent": (3, "Agent", "role"),
    "skill": (4, "Skill", "tool"),
    "tool": (5, "Tool", "authority"),
    "authority": (7, "Authority", "tool"),
    "enabling-skill": (8, "Enabling skill", "skill"),
}
CLAUSES = {"conventions.html": "Conventions", "interpretation.html": "Cross-cutting interpretation"}
LEGACY = {}
COUNTERS = {}
for position, (slug, (number, title, related)) in enumerate(TOPICS.items()):
    page = slug + ".html"
    CLAUSES[page] = title
    counter = "counterexamples" + (f"_{position}" if position else "")
    COUNTERS[slug] = counter
    for anchor in (slug, slug + "-grammar", counter):
        LEGACY[anchor] = page + "#" + anchor
LEGACY["three-verdicts"] = "enabling-skill.html#three-verdicts"


def split_guide(markdown):
    markdown = markdown.replace('<a name="start-here"></a>\n\n## Reference lookup',
                                '## Reference lookup {#start-here}')
    overview, *sections = markdown.split("\n## ")  # Keep the first two introductory sections.
    introduction = "\n## ".join([overview, *sections[:2]])
    # The landing panel supplies the introduction on Pages.
    pages = {"index.html": "# ASXP\n" + introduction[introduction.index("## "):]}
    for section in sections[2:]:
        heading, text = section.split("\n", 1)
        slug = heading.lower().replace(" ", "-")
        number, title, related = TOPICS[slug]
        target = slug + ".html"
        counter = COUNTERS[slug]
        text = text.replace("the definitions above", "the [shared definitions](conventions.html#names)")
        text = text.replace("the Role declaration above", "the [Role declaration](role.html#role-example)")
        definition, rest = text.split(f"### {title} grammar\n")
        rules, failures = rest.split("### Counterexamples\n")
        # Source links may place a caption before the example's declaration.
        marker = f'<a name="{slug}-example"></a>\n\n'
        if marker in rules:
            grammar, example = rules.split(marker, 1)
        else:
            grammar, fence, snippet = rules.partition("```text\n")
            if not fence:
                raise ValueError(f"Missing example for {title}")
            example = fence + snippet
        # Keep each old fragment on its original passage, including repeated labels.
        failures = failures.replace("### Three verdicts", "## 8.4 Three verdicts {#three-verdicts}")
        related_title = TOPICS[related][1]
        references = (f"[1.1 Names and references](conventions.html#names) · "
                      f"[{related_title} grammar]({related}.html#{related}-grammar) · "
                      "[9.1 Diagnosis](interpretation.html#diagnosis)")
        pages[target] = (
            f"# {number} {title} {{#{slug}}}\n\n{definition}\n"
            f"## {number}.1 {title} grammar {{#{slug}-grammar}}\n\n{references}\n\n{grammar}"
            f"## {number}.2 Example {{#{slug}-example}}\n\n{example}"
            f"## {number}.3 Counterexamples {{#{counter}}}\n\n{failures}"
        )
    return pages


def update_references(content):
    content = re.sub(r'<a name="([\w-]+)"></a>\n\n(#+ [^\n]+)', r'\2 {#\1}', content)
    content = re.sub(r'\]\(index.html#([\w-]+)-example\)',
                     r'](\1.html#\1-example)', content)
    return re.sub(r"\]\((?:index.html)?#([\w-]+)\)",
                  lambda m: "](" + LEGACY[m[1]] + ")" if m[1] in LEGACY else m[0], content)
