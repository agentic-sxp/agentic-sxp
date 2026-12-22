<a name="conventions"></a>

# 1 Conventions

A production defines a syntactic form. The name on the left of the equals sign identifies the form. The right side specifies the required tokens. Whitespace separates tokens in a declaration.

| Notation | Meaning |
| --- | --- |
| Quoted text | Literal token |
| Unquoted name | Reference to another production |
| Comma | Sequence in the stated order |
| Vertical bar | Alternative |
| Braces | Zero or more repetitions |
| Ellipsis | Inclusive range |
| Paired question marks | Character constraint expressed in words |
| Semicolon | End of a production |

Grammar punctuation is separate from the literal characters required by a production.

<a name="names"></a>

## 1.1 Names and references

The [shared lexical productions](https://agentic-sxp.github.io/agentic-sxp/role.html#role-grammar) define Id and String. An identifier begins with an ASCII letter and continues with ASCII letters, decimal digits or hyphens. A string contains at least one character between double quotes. Embedded double quotes and newlines are invalid.

Resolve each reference against the complete declaration set, regardless of order. Exactly one target of the required kind must match. A display name cannot substitute for an identifier. ASXP does not define a universal namespace across kinds.

| Reference | Required target |
| --- | --- |
| [AgentId](https://agentic-sxp.github.io/agentic-sxp/agent.html#agent-grammar) | Agent |
| [RoleRef](https://agentic-sxp.github.io/agentic-sxp/role.html#role-grammar) | Role |
| [SkillRef](https://agentic-sxp.github.io/agentic-sxp/skill.html#skill-grammar) | Skill |
| [ToolRef](https://agentic-sxp.github.io/agentic-sxp/tool.html#tool-grammar) | Tool |
| [StepId](https://agentic-sxp.github.io/agentic-sxp/procedure.html#procedure-grammar) | Step within its procedure |

A procedure names its steps directly in its `steps` sequence. There is no separate step declaration. To resolve a `StepId`, look for exactly one step with that identifier in the enclosing procedure. A step in another procedure cannot supply a missing match or make a local match ambiguous. Equal spellings in separate procedures imply neither shared execution nor equivalent implementation.

## 1.2 Required fields

A production requires every component except those omitted through an alternative or repetition. A relationship may itself be optional. Supplying an [enabling reference](https://agentic-sxp.github.io/agentic-sxp/enabling-skill.html#enabling-skill-grammar) requires all its fields.

[Worked identifier and assignment syntax](https://agentic-sxp.github.io/agentic-sxp/examples.html#identifier-syntax)
