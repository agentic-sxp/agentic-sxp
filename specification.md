# Specification

An ASXP specification is a set of declarations. Each declaration defines an entity or states a relationship. The grammar determines which statements are well formed. The interpretation rules determine which claims those statements support.

## Clause directory

| Clause | Subject | Formal reference |
| --- | --- | --- |
| [1 Conventions](https://agentic-sxp.github.io/agentic-sxp/conventions.html#conventions) | Notation and identifiers | [Reference resolution](https://agentic-sxp.github.io/agentic-sxp/conventions.html#names) |
| [2 Role](https://agentic-sxp.github.io/agentic-sxp/role.html#role) | Responsibility and boundary | [Role and shared types](https://agentic-sxp.github.io/agentic-sxp/role.html#role-grammar) |
| [3 Agent](https://agentic-sxp.github.io/agentic-sxp/agent.html#agent) | Performer identity | [Assignment](https://agentic-sxp.github.io/agentic-sxp/agent.html#agent-grammar) |
| [4 Skill](https://agentic-sxp.github.io/agentic-sxp/skill.html#skill) | Reusable expertise | [Use and denial](https://agentic-sxp.github.io/agentic-sxp/skill.html#skill-grammar) |
| [5 Tool](https://agentic-sxp.github.io/agentic-sxp/tool.html#tool) | Operation, input and result | [Access and denial](https://agentic-sxp.github.io/agentic-sxp/tool.html#tool-grammar) |
| [6 Procedure](https://agentic-sxp.github.io/agentic-sxp/procedure.html#procedure) | Sequence and completion | [Required steps](https://agentic-sxp.github.io/agentic-sxp/procedure.html#procedure-grammar) |
| [7 Authority](https://agentic-sxp.github.io/agentic-sxp/authority.html#authority) | Scoped decision right | [Grant and denial](https://agentic-sxp.github.io/agentic-sxp/authority.html#authority-grammar) |
| [8 Enabling skill](https://agentic-sxp.github.io/agentic-sxp/enabling-skill.html#enabling-skill) | Expertise applied to tool use | [Optional reference](https://agentic-sxp.github.io/agentic-sxp/enabling-skill.html#enabling-skill-grammar) |
| [9 Interpretation](https://agentic-sxp.github.io/agentic-sxp/interpretation.html#interpretation) | Validity and inference | [Claim status](https://agentic-sxp.github.io/agentic-sxp/interpretation.html#scope) |

## Scope of the rules

An interpreter checks syntax, resolves typed references across the complete set and evaluates applicable statements together. Declaration order has no priority. Order within a procedure is mandatory.

The rules describe what a specification establishes. They do not define a transport, enforce a policy or prove execution. The [conceptual model](model.md) explains the relationships. [Worked examples](https://agentic-sxp.github.io/agentic-sxp/examples.html#declaration-reference) apply the rules to individual declarations.
