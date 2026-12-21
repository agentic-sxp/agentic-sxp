<a name="conventions"></a>

# 1 Conventions

Start with one line from the [museum handover](model.md).

```text
agent finch performs file-check
```

How could we write the same kind of statement for a different agent? The [assignment rule](README.md#agent-grammar) shows which words stay fixed and where to put names.

```ebnf
Assignment = "agent", AgentId, "performs", RoleRef ;
```

Keep **agent** and **performs**. Put the performer's identifier in the AgentId position and the role’s identifier in the RoleRef position. Here those names are `finch` and `file-check`. The words fit the pattern even if someone misspells a name. That is why you must also look up both names.

A pattern like this is called a **production**. Quoted tokens in the grammar are literal. A comma joins parts in order, a vertical bar offers alternatives, braces allow zero or more repetitions and a semicolon ends the production. The declarations themselves do not include those separators.

<a name="names"></a>

## 1.1 Names and references

[Role grammar](README.md#role-grammar) defines the shared Id and String productions. An identifier starts with a letter and continues with letters, digits or hyphens. A string contains at least one character inside double quotes, with no embedded quote or newline. Whitespace separates tokens. For example, `review-2` fits Id and `2-review` fails at the initial Letter.

Resolve references against the full declaration set, independent of declaration order. A reference needs one unambiguous target of the named kind. A matching display name cannot substitute for an identifier. Use distinct identifiers for different duties. The grammar does not establish a universal namespace policy across kinds.

- [AgentId](README.md#agent-grammar) names a performer.
- [RoleRef](README.md#role-grammar) identifies the role in an assignment.
- [SkillRef](README.md#skill-grammar) identifies expertise.
- [ToolRef](README.md#tool-grammar) identifies an operation.
- [StepId](README.md#procedure-grammar) names a step within its procedure.

<a name="examples"></a>

## 1.2 Reading the examples

Read each example in its stated context. Fragments can refer to declarations on another page. For example, the agent example supplies Mira and Jules for the role assignment swap. Before and after are alternatives. Combining them would describe a different case. A reference to an [enabling skill](README.md#enabling-skill-grammar) is optional. When supplied, its agent, tool, skill and explanation are required.
