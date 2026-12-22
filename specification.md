# Specification

An ASXP specification is a set of declarations. Each declaration defines an entity or states a relationship. The grammar determines which statements are well formed. The interpretation rules determine which claims those statements support.

## Clause directory

| Clause | Subject | Formal reference |
| --- | --- | --- |
| [1 Conventions](conventions.md#conventions) | Notation and identifiers | [Reference resolution](conventions.md#names) |
| [2 Role](README.md#role) | Responsibility and boundary | [Role and shared types](README.md#role-grammar) |
| [3 Agent](README.md#agent) | Performer identity | [Assignment](README.md#agent-grammar) |
| [4 Skill](README.md#skill) | Reusable expertise | [Use and denial](README.md#skill-grammar) |
| [5 Tool](README.md#tool) | Operation, input and result | [Access and denial](README.md#tool-grammar) |
| [6 Procedure](README.md#procedure) | Sequence and completion | [Required steps](README.md#procedure-grammar) |
| [7 Authority](README.md#authority) | Scoped decision right | [Grant and denial](README.md#authority-grammar) |
| [8 Enabling skill](README.md#enabling-skill) | Expertise applied to tool use | [Optional reference](README.md#enabling-skill-grammar) |
| [9 Interpretation](interpretation.md#interpretation) | Validity and inference | [Claim status](interpretation.md#scope) |

## Scope of the rules

An interpreter checks syntax, resolves typed references across the complete set and evaluates applicable statements together. Declaration order has no priority. Order within a procedure is mandatory.

The rules describe what a specification establishes. They do not define a transport, enforce a policy or prove execution. The [conceptual model](model.md) explains the relationships. [Worked examples](https://agentic-sxp.github.io/agentic-sxp/examples.html#declaration-reference) apply the rules to individual declarations.
