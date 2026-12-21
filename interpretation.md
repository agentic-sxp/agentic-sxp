# 9 Cross-cutting interpretation {#interpretation}

Ask three questions in order. Does the declaration fit a production? Does each reference identify one target of the required kind? Which claims follow from the resulting facts? A failure at one stage cannot supply missing evidence at another.

## 9.1 Diagnose a claim {#diagnosis}

Use the [enabling example](enabling-skill.html#enabling-skill-example) with Mira, lookup and ambiguity-detection. Replace the access line alone in each trial. Keep the tool, skill, expertise and explanatory reference fixed.

- `agent mira has-access lookup` fits [Access](tool.html#tool-grammar) and resolves both identifiers. Mira has declared access. Runtime availability and approval remain unknown.
- `agent mira has-access` fails Access at the required ToolRef.
- `agent mira has-access missing` fits Access but no tool named missing exists.
- `agent mira has-access ambiguity-detection` fits Access but names a skill where a tool is required.
- `skill ambiguity-detection has-tool lookup` and `skill ambiguity-detection grants-access mira lookup` each fail [Skill](skill.html#skill-grammar) where it requires `means`. Neither can match Access, which starts with `agent`.

In the failed trials the replacement supplies no usable access evidence. The retained explanation cannot repair the declaration. Omit the line altogether and access is unknown. Replace it with `agent mira has-no-access lookup` and access is denied even though the explanation remains.

## 9.2 Decide what is known {#scope}

In the [authority example](authority.html#authority-example), keep Mira’s lack of recorder access fixed. Her grant covers approval of article A revision 1 for editorial release. A claim about revision 2 is unsupported. Without a grant or denial for revision 2, its permission is unknown.

Remove the revision 1 grant and that permission becomes unknown. Replace it with a matching denial and permission is denied. Retain both and the claims conflict in either order. An applicable explicit resolution rule could settle the conflict. Without one it remains open. The grammar supplies no default winner.

A procedure requires a separate trace for [order and completion](procedure.html#procedure-grammar). An assignment, a successful operation or evidence of expertise cannot supply approval. Whether another system preserves these distinctions and what it might exchange remain open questions.
