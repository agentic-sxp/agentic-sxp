# Agentic Specification Exchange Protocol (ASXP)

ASXP is a vendor-neutral protocol for exchanging agent specifications. An author declares how agent work is organized. An interpreter checks the declarations’ form, resolves references and applies the interpretation rules. Two interpreters evaluating the same claim must agree on its status when the declarations, meanings and scope match. The four possible results are supported, denied, unknown and in conflict. This lets systems compare responsibilities and decision rights without relying on names alone.

The six concepts are **Role**, **Agent**, **Skill**, **Tool**, **Procedure** and **Authority**. A Tool defines an operation. A separate access declaration states which agent may attempt the operation. An optional enabling-skill reference relates expertise to a tool operation. It explains that relation but grants no access or authority.

ASXP governs declaration and interpretation, not message transport or execution. A valid declaration establishes what the author states; it does not prove a system enforces that statement, that a tool is currently available, or that work was performed.

[Contribute](CONTRIBUTING.md) · [Live guide](https://agentic-sxp.github.io/agentic-sxp/) · [Privacy](https://agentic-sxp.github.io/agentic-sxp/privacy.html)

[Status and limits](https://agentic-sxp.github.io/agentic-sxp/protocol.html#status-and-limits) · [Read the live protocol overview](https://agentic-sxp.github.io/agentic-sxp/protocol.html#protocol)

[Protocol overview](proposal.md) · [Conceptual model](model.md) · [Specification](specification.md) · [Worked examples](consistency.md)

## The protocol in one view

Systems can use identical role names while assigning different duties or granting different rights. ASXP makes these differences explicit in a **specification**, a set of statements called **declarations**.

Authors declare assignments, expertise, access, required steps and decision rights separately. Interpreters check each declaration for syntax, reference validity and meaning under [§9.1](https://agentic-sxp.github.io/agentic-sxp/interpretation.html#diagnosis). Grammar alone does not establish a right. Under [§9.2](https://agentic-sxp.github.io/agentic-sxp/interpretation.html#scope), interpreters evaluate the same declarations for skill use, tool access or decision authority. With the same meanings, agent and relationship, and applicable subject and scope, they must agree whether that claim is supported, denied, unknown or in conflict.

This allows two teams to compare the meaning of their specifications independently of the software they run. The protocol leaves message transport and execution to the systems involved. Proving that a system enforces its declarations requires separate evidence.

The [conceptual model](model.md) defines how responsibility, assignment, expertise, access, procedures and authority relate. An optional enabling reference explains how a skill supports an agent’s use of a tool. It establishes neither expertise nor access. The [specification](specification.md) gives the formal rules. [Worked examples](consistency.md) show their application. Local policy results and evidence of actual execution remain separate.

<a name="start-here"></a>

## Reference lookup

| Subject | Definition | Formal rule |
| --- | --- | --- |
| Responsibility and boundary | [Role](https://agentic-sxp.github.io/agentic-sxp/role.html#role) | [Role grammar](https://agentic-sxp.github.io/agentic-sxp/role.html#role-grammar) |
| Performer and assignment | [Agent](https://agentic-sxp.github.io/agentic-sxp/agent.html#agent) | [Agent grammar](https://agentic-sxp.github.io/agentic-sxp/agent.html#agent-grammar) |
| Reusable expertise | [Skill](https://agentic-sxp.github.io/agentic-sxp/skill.html#skill) | [Skill grammar](https://agentic-sxp.github.io/agentic-sxp/skill.html#skill-grammar) |
| Operation and access | [Tool](https://agentic-sxp.github.io/agentic-sxp/tool.html#tool) | [Tool grammar](https://agentic-sxp.github.io/agentic-sxp/tool.html#tool-grammar) |
| Expertise applied to an operation | [Enabling skill](https://agentic-sxp.github.io/agentic-sxp/enabling-skill.html#enabling-skill) | [Enabling skill grammar](https://agentic-sxp.github.io/agentic-sxp/enabling-skill.html#enabling-skill-grammar) |
| Required order and completion | [Procedure](https://agentic-sxp.github.io/agentic-sxp/procedure.html#procedure) | [Procedure grammar](https://agentic-sxp.github.io/agentic-sxp/procedure.html#procedure-grammar) |
| Decision rights | [Authority](https://agentic-sxp.github.io/agentic-sxp/authority.html#authority) | [Authority grammar](https://agentic-sxp.github.io/agentic-sxp/authority.html#authority-grammar) |

[Clause directory](https://agentic-sxp.github.io/agentic-sxp/specification.html#clause-directory) · [Conventions](conventions.md) · [Cross-cutting interpretation](interpretation.md) · [Interpretation and limits](https://agentic-sxp.github.io/agentic-sxp/protocol.html#status-and-limits)

## Role

A role specifies the outcome for which a performer is responsible and the boundary within which that duty applies. Separating the duty from its performer preserves responsibility across changes in assignment.

### Role grammar

```ebnf
Role = "role", RoleId, "owns", Outcome, "within", Boundary ;
RoleRef = RoleId ;
Assignment = "agent", AgentId, "performs", RoleRef ;
Outcome = String ;
Boundary = String ;
RoleId = Id ;
AgentId = Id ;
Id = Letter, { Letter | Digit | "-" } ;
String = '"', Character, { Character }, '"' ;
Letter = "A" … "Z" | "a" … "z" ;
Digit = "0" … "9" ;
Character = ? any character except double quote or newline ? ;
```

### Interpretation

Whitespace separates tokens. Identifiers start with a letter and may contain letters, digits and hyphens. Double quotes delimit nonempty outcome and boundary text. Quotes and newlines cannot occur inside that text.

RoleId names one role within the declaration set. Outcome and Boundary name the result and its scope. References must resolve to one declaration. Two different duties under the same RoleId conflict. Use distinct scoped identifiers or resolve the conflicting declarations before relying on the reference.

### Constraints

The outcome must describe a result. A performer, operation or artifact name alone does not define a duty. Replacing the outcome or boundary changes the duty. An assignment alone establishes no expertise, access, completion or authority.

[Worked role declaration](https://agentic-sxp.github.io/agentic-sxp/examples.html#role-example) · [Role and assignment errors](https://agentic-sxp.github.io/agentic-sxp/examples.html#role-errors)

## Procedure

A procedure specifies an ordered sequence of required steps and an observable completion condition. The sequence constrains execution independently of the performer or the expertise required for each step.

### Procedure grammar

```ebnf
Procedure = "procedure", ProcedureId, "steps", StepId, { "then", StepId }, "complete-when", Completion ;
ProcedureId = Id ;
StepId = Id ;
Completion = String ;
```

### Interpretation

Id and String use the [shared definitions](https://agentic-sxp.github.io/agentic-sxp/conventions.html#names). A step’s identity depends on its procedure and its `StepId`. An occurrence is a position in the sequence. Count positions to determine order and use the local identifier to determine which step each position names.

The grammar allows the same identifier at more than one position. Its local meaning follows the [resolution rule](https://agentic-sxp.github.io/agentic-sxp/conventions.html#names). Section 6 imposes no distinct-name constraint. A satisfying trace must provide an occurrence for every position in order: one occurrence cannot follow itself to satisfy the next position. The protocol does not specify how execution events map to sequence positions, or how many log entries or tool invocations represent them.

The order of the identifiers is mandatory. Completion states an observable condition. A trace satisfies the procedure only when every required step occurs in order and the completion condition holds. A report alone cannot establish that the steps occurred. Contradictory mandatory ordering for the same pair of occurrences makes a procedure impossible to satisfy.

### Constraints

At least one step is required. Each additional step follows the preceding step. An omitted or reversed step violates the sequence even if the final condition holds. A valid sequence with an unmet condition is incomplete. Without an execution trace, performance is unknown. A procedure assigns no role or permission. Applying a particular procedure to a role requires a separate policy. ASXP defines no role-to-procedure declaration.

[Worked procedure declaration](https://agentic-sxp.github.io/agentic-sxp/examples.html#procedure-example) · [Procedure order errors](https://agentic-sxp.github.io/agentic-sxp/examples.html#procedure-errors)

## Agent

An agent is a human or software performer. An assignment binds the agent to a role. Separate identifiers allow a declaration set to change the performer without redefining the duty.

### Agent grammar

```ebnf
Agent = "agent", AgentId, "kind", AgentKind, "named", DisplayName ;
AgentKind = "human" | "software" ;
DisplayName = String ;
Assignment = "agent", AgentId, "performs", RoleRef ;
```

### Interpretation

AgentId, RoleRef and String use the [Role productions](https://agentic-sxp.github.io/agentic-sxp/role.html#role-grammar). An AgentId identifies one agent in the declaration set. Display names may repeat. Each assignment must resolve its AgentId to one agent and its RoleRef to one role. A tool cannot serve as a role. A missing or ambiguous reference cannot establish an assignment.

### Constraints

The agent kind and a nonempty display name are required. The display name cannot substitute for the identifier. Neither the existence of a role nor that of an agent implies an assignment. The assignment establishes no skill, access, execution, readiness or decision right.

[Worked agent assignment](https://agentic-sxp.github.io/agentic-sxp/examples.html#agent-example) · [Unresolved agent assignments](https://agentic-sxp.github.io/agentic-sxp/examples.html#agent-errors)

## Skill

A skill describes reusable knowledge or craft. A skill use attributes that expertise to an agent independently of any role. Multiple agents can apply the same skill to different outcomes.

### Skill grammar

```ebnf
Skill = "skill", SkillId, "means", Expertise ;
SkillId = Id ;
Expertise = String ;
SkillUse = "agent", AgentId, "can-apply", SkillRef ;
SkillRef = SkillId ;
SkillDenial = "agent", AgentId, "cannot-apply", SkillRef ;
```

### Interpretation

Id, String and AgentId use the [shared definitions](https://agentic-sxp.github.io/agentic-sxp/conventions.html#names). A SkillId names one kind of expertise. Each SkillUse or SkillDenial must resolve its agent and skill references. A positive declaration asserts the agent can apply the skill. An explicit denial contradicts that claim. Without either declaration the claim is unknown. Optional references may point to external teaching material. The grammar has no field for them. These declarations do not assign roles or grant authority.

### Constraints

Instructions can teach a skill and an artifact can result from its use. Neither establishes expertise. Skill declarations cannot own tools, confer access, grant authority or supply required steps. An explicit denial and a matching assertion conflict.

[Worked skill declarations](https://agentic-sxp.github.io/agentic-sxp/examples.html#skill-example) · [Invalid skill claims](https://agentic-sxp.github.io/agentic-sxp/examples.html#skill-errors)

## Tool

A tool defines an operation by its input and result. Access states whether an agent may attempt the operation through that tool. Defining the operation separately allows agents to gain or lose access without changing the operation.

### Tool grammar

```ebnf
Tool = "tool", ToolId, "operation", Operation, "input", Input, "result", Result ;
ToolId = Id ;
ToolRef = ToolId ;
Operation = String ;
Input = String ;
Result = String ;
Access = "agent", AgentId, "has-access", ToolRef ;
AccessDenial = "agent", AgentId, "has-no-access", ToolRef ;
```

[Worked example: viewing and recording in one console](https://agentic-sxp.github.io/agentic-sxp/examples.html#viewing-and-recording-in-one-console)

### Interpretation

Id, String and AgentId use the [shared definitions](https://agentic-sxp.github.io/agentic-sxp/conventions.html#names). One user interface may expose multiple tools. Each ToolId names one operation with its input and result. Access and AccessDenial must resolve to an agent and a tool. Access asserts permission to attempt that specific operation. AccessDenial explicitly denies that permission. Without either declaration access is unknown. A tool declaration alone grants nobody access. A skill describes expertise and cannot own a tool or grant access to an agent. The grammar has no production for either relationship.

### Constraints

Both input and result descriptions are required. Access applies only to the named agent and tool. A different tool providing the same operation requires separate access evidence. An outage does not revoke access. Successful execution requires independent evidence and implies neither expertise nor decision authority.

[Worked tool access declarations](https://agentic-sxp.github.io/agentic-sxp/examples.html#tool-example) · [Invalid tool access claims](https://agentic-sxp.github.io/agentic-sxp/examples.html#tool-errors)

## Authority

Authority is the right of an agent to make a specified decision about a subject within a scope. A grant bounds the right independently of the responsibility for the work or the means of recording the decision.

### Authority grammar

```ebnf
Authority = "agent", AgentId, "may-decide", Decision, "on", Subject, "within", Scope ;
AuthorityDenial = "agent", AgentId, "may-not-decide", Decision, "on", Subject, "within", Scope ;
Decision = String ;
Subject = String ;
Scope = String ;
```

### Interpretation

AgentId and String use the [shared definitions](https://agentic-sxp.github.io/agentic-sxp/conventions.html#names). Each AgentId must resolve to one agent. Decision, Subject and Scope identify the permitted decision and its limits. A grant applies only to the stated combination. An explicit denial contradicts permission for that combination. Without either, permission is unknown. A grant and denial for the same combination conflict. Apply a resolution rule only if one is explicitly stated and applicable. Otherwise report the conflict for a decision. Declaration order alone supplies no precedence.

### Constraints

The decision, subject and scope are all required. A change to any of them requires a separate applicability check. Assignment, expertise, tool access and successful recording cannot supply a missing grant. Identity across revisions depends on the subject definition. ASXP supplies no automatic equivalence between revisions.

[Worked authority declarations](https://agentic-sxp.github.io/agentic-sxp/examples.html#authority-example) · [Authority scope and conflict errors](https://agentic-sxp.github.io/agentic-sxp/examples.html#authority-errors)

## Enabling skill

An enabling skill is expertise that supports an agent’s use of a tool. The enabling reference records how that expertise helps the agent carry out the operation. ASXP recommends including this explanation when the relationship is relevant.

### Enabling skill grammar

```ebnf
EnablingReference = "agent", AgentId, "uses", ToolRef, "enabled-by", SkillRef, "because", Explanation ;
Explanation = String ;
```

### Interpretation

AgentId, ToolRef, SkillRef and String use the [shared definitions](https://agentic-sxp.github.io/agentic-sxp/conventions.html#names). The agent, tool and skill references must each resolve to the corresponding declaration. The explanation describes how the skill helps the agent perform that operation. An EnablingReference is optional. Its presence does not establish SkillUse, Access, procedural readiness or Authority. A missing target invalidates the reference. Once all targets resolve, evaluate expertise and access independently under the [claim status rules](https://agentic-sxp.github.io/agentic-sxp/interpretation.html#scope). A matching assertion and denial for the same requirement conflict. In the absence of conflict, a denial of either requirement contradicts the claim of skilled use. If either requirement lacks evidence and neither is denied, the claim remains unknown.

### Constraints

Omission leaves all independent declarations intact. When present, the reference requires all three identifiers and a nonempty explanation. Describing how a skill helps cannot override a denial. A skill cannot be the owner or grantor of tool access.

[Worked enabling-skill reference](https://agentic-sxp.github.io/agentic-sxp/examples.html#enabling-skill-example) · [Enabling-skill errors and denied claims](https://agentic-sxp.github.io/agentic-sxp/examples.html#enabling-skill-errors)
