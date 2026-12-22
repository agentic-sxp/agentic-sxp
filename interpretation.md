<a name="interpretation"></a>

# 9 Cross-cutting interpretation

Ask three questions in order. Does the declaration fit a production? Does each reference identify one target of the required kind? Which claims follow from the resulting facts? A failure at one stage cannot supply missing evidence at another.

<a name="museum"></a>

## What survives a change of season?

At the [museum loan desk](README.md#authority), Kim may approve the spring loan of *The Crossing*. Finch checks the file and has an explicit denial for the same decision. Take those declarations unchanged. Move the exhibition to autumn.

| Question | Spring | Autumn |
| --- | --- | --- |
| Who owes the report? | Finch | Finch |
| May Kim approve? | Yes | Unknown |
| May Finch approve? | No | Unknown |

Why does the first row stay put? The [role](README.md#role) covers museum loans in any season. Both decision clauses name spring. Neither settles autumn. The museum may have a broader policy, but we would need to see it before relying on it.

**Disagree?** Point to the words that you think carry permission across seasons. Compare a different case, loan 42 with a [grant tied to the collection](consistency.md#challenge-a-clause) and explain whether a change of dates would also change the identity of the loan. ASXP leaves that question to the people defining the subject. [Try transferring the decision to Finch](consistency.md#what-if-finch-gets-the-final-say).

<a name="diagnosis"></a>

## 9.1 Diagnose a claim

Use the [enabling example](README.md#enabling-skill-example) with Mira, lookup and ambiguity-detection. Replace the access line alone in each trial. Keep the tool, skill, expertise and explanatory reference fixed.

- `agent mira has-access lookup` fits [Access](README.md#tool-grammar) and resolves both identifiers. Mira has declared access. Runtime availability and approval remain unknown.
- `agent mira has-access` fails Access at the required ToolRef.
- `agent mira has-access missing` fits Access but no tool named missing exists.
- `agent mira has-access ambiguity-detection` fits Access but names a skill where a tool is required.
- `skill ambiguity-detection has-tool lookup` and `skill ambiguity-detection grants-access mira lookup` each fail [Skill](README.md#skill-grammar) where it requires `means`. Neither can match Access, which starts with `agent`.

In the failed trials the replacement supplies no usable access evidence. The retained explanation cannot repair the declaration. Omit the line altogether and access is unknown. Replace it with `agent mira has-no-access lookup` and access is denied even though the explanation remains.

<a name="scope"></a>

## 9.2 Decide what is known

In the **Split desk** [authority example](README.md#authority-example), keep Mira’s lack of recorder access fixed. Her grant covers approval of article A revision 1 for editorial release. A claim about revision 2 is unsupported. Without a grant or denial for revision 2, its permission is unknown.

Remove the revision 1 grant and that permission becomes unknown. Replace it with a matching denial and permission is denied. Retain both and the claims conflict in either order. An applicable explicit resolution rule could settle the conflict. Without one it remains open. The grammar supplies no default winner.

A procedure requires a separate trace for [order and completion](README.md#procedure-grammar). An assignment, a successful operation or evidence of expertise cannot supply approval. Whether another system preserves these distinctions and what it might exchange remain open questions.

<a name="audit"></a>

## 9.3 Trace a disputed approval

Start with the **Split desk** [two editors](README.md#authority-example). Keep the recorder and both agent declarations fixed. Make one change per trial. Each trial starts again from the original declarations.

| Change | First check that matters | What survives |
| --- | --- | --- |
| Delete the scope from Mira’s grant | Authority requires `within` and Scope after Subject. The sentence is incomplete. | Her lack of recorder access is still explicit. |
| Replace Mira’s identifier with undeclared `mina` | Syntax fits, but AgentId has no target. | The line grants Mira nothing. Jules still has access. |
| Use `approval-recorder` as AgentId | That name identifies a tool only. AgentId needs an agent. | The operation remains defined. |
| Omit Mira’s grant | No declaration establishes the right or its denial. | The permission is unknown. |
| Replace `may-decide` with `may-not-decide` | AuthorityDenial names the same decision, subject and scope. | The permission is denied. |
| Add that denial alongside the original grant | Two applicable declarations conflict in either order. | Neither overrides the other by position. |
| Ask about revision 2 instead | The subject differs from the grant. | Revision 1 remains covered. Revision 2 is unknown. |

Finally, give Jules a receipt without changing any declaration. The operation succeeded in this hypothetical trace. The explicit denial still applies. The error would be inferring permission from execution. No new grammar rule is needed to explain it.
