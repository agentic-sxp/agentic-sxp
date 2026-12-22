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
MOVED = {}
for position, (slug, (number, title, related)) in enumerate(TOPICS.items()):
    page = slug + ".html"
    CLAUSES[page] = title
    counter = "counterexamples" + (f"_{position}" if position else "")
    for anchor in (slug, slug + "-grammar"):
        LEGACY[anchor] = page + "#" + anchor
    MOVED[page] = {
        slug + "-example": "consistency.html#" + slug + "-example",
        counter: "consistency.html#" + slug + "-errors",
    }
    LEGACY.update(MOVED[page])
LEGACY["three-verdicts"] = "consistency.html#three-verdicts"
MOVED["enabling-skill.html"]["three-verdicts"] = LEGACY["three-verdicts"]
MOVED["interpretation.html"] = {"museum": "consistency.html#museum"}
MOVED["conventions.html"] = {"examples": "consistency.html#declaration-reference"}
MOVED["specification.html"] = {"follow-the-receipt": "consistency.html#what-changes-with-access"}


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
        definition, rest = text.split(f"### {title} grammar\n")
        grammar, rest = rest.split("### Interpretation\n")
        meaning, limits = rest.split("### Constraints\n")
        related_title = TOPICS[related][1]
        references = (f"[1.1 Names and references](conventions.html#names) · "
                      f"[{related_title} grammar]({related}.html#{related}-grammar) · "
                      "[9.1 Declaration validity](interpretation.html#diagnosis)")
        pages[target] = (
            f"# {number} {title} {{#{slug}}}\n\n{definition}\n"
            f"## {number}.1 {title} grammar {{#{slug}-grammar}}\n\n{references}\n\n{grammar}"
            f"## {number}.2 Interpretation {{#{slug}-meaning}}\n\n{meaning}"
            f"## {number}.3 Constraints {{#{slug}-constraints}}\n\n{limits}"
        )
    return pages


def update_references(content):
    content = re.sub(r'<a name="([\w-]+)"></a>\n\n(#+ [^\n]+)', r'\2 {#\1}', content)
    return re.sub(r"\]\((?:index.html)?#([\w-]+)\)",
                  lambda m: "](" + LEGACY[m[1]] + ")" if m[1] in LEGACY else m[0], content)
