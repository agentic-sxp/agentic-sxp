# 1 Conventions {#conventions}

Read each production as a rule for a declaration. Quoted tokens in the grammar are literal. A comma joins parts in order, a vertical bar offers alternatives, braces allow zero or more repetitions and a semicolon ends the production. The declarations themselves do not include those separators.

## 1.1 Names and references {#names}

[Role grammar](role.html#role-grammar) defines the shared Id and String productions. An identifier starts with a letter and continues with letters, digits or hyphens. A string contains at least one character inside double quotes, with no embedded quote or newline. Whitespace separates tokens. For example, `review-2` fits Id and `2-review` fails at the initial Letter.

Resolve references against the full declaration set, independent of declaration order. A reference needs one unambiguous target of the named kind. A matching display name cannot substitute for an identifier. Use distinct identifiers for different duties. The grammar does not establish a universal namespace policy across kinds.

- [AgentId](agent.html#agent-grammar) names a performer.
- [RoleRef](role.html#role-grammar) identifies the role in an assignment.
- [SkillRef](skill.html#skill-grammar) identifies expertise.
- [ToolRef](tool.html#tool-grammar) identifies an operation.
- [StepId](procedure.html#procedure-grammar) names a step within its procedure.

## 1.2 Reading the examples {#examples}

Read each example in its stated context. Fragments can refer to declarations on another page. For example, the agent example supplies Mira and Jules for the role assignment swap. Before and after are alternatives. Combining them would describe a different case. A reference to an [enabling skill](enabling-skill.html#enabling-skill-grammar) is optional. When supplied, its agent, tool, skill and explanation are required.
