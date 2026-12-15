# ASXP
## Role
A role owns a named outcome within a stated boundary. Its identity survives a change of performer.

An agent performs the role. The role itself does not identify a person, a tool or a finished report. Responsibility for an outcome does not establish expertise, tool access, procedural readiness or decision authority.

### Grammar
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
Whitespace separates tokens. Identifiers start with a letter and may contain letters, digits and hyphens. Double quotes delimit nonempty outcome and boundary text. Quotes and newlines cannot occur inside that text.

RoleId names one role within the declaration set. Outcome and Boundary name the result and its scope. References must resolve to one declaration. Two different duties under the same RoleId conflict. Use distinct scoped identifiers or resolve the conflicting declarations before relying on the reference.

```text
role editorial-review owns "identification of unsupported claims" within "draft review"
agent Mira performs editorial-review
```

```text
Before: Mira → performs → editorial-review → owns → identification of unsupported claims
After:  Jules → performs → editorial-review → owns → identification of unsupported claims
```

After the swap, the declaration remains unchanged and the assignment is: 

```text
agent Jules performs editorial-review
```

Replacing Mira with Jules leaves the role and outcome unchanged. Neither assignment establishes final publication approval. A name, a tool or a report alone cannot specify the outcome and boundary owned by a role.

```text
role editorial-review owns "publication approval" within "release"
role editorial-review owns "identification of unsupported claims" within "draft review"
```
This pair conflicts. The same identifier cannot silently refer to both duties.

### Counterexamples
- `role Mira` lacks the owned outcome and boundary. A name alone cannot declare a role.
- `role editor owns "spreadsheet" within "review"` names a tool rather than an outcome. State what result is owned.
- `role editor owns "review-report" within "review"` names a finished artifact without specifying the outcome it represents.
- `agent Mira performs missing-role` is readable but invalid when no such role is declared.
- `role editor owns "claim review" within "draft"
agent Mira performs editor` does not establish permission to approve publication. An explicit denial of that permission contradicts the permission claim. Without evidence, permission remains unknown.

A different outcome such as identifying outdated claims changes the obligation even if the performer stays the same. No enabler reference is required for a role declaration.

## Procedure
A procedure defines the steps required to carry out a routine, their order and the condition for completion. It exists before anyone is assigned. A skill can help someone perform a step. It cannot supply the step or its order.

### Grammar
```ebnf
Procedure = "procedure", ProcedureId, "steps", StepId, { "then", StepId }, "complete-when", Completion ;
ProcedureId = Id ;
StepId = Id ;
Completion = String ;
```
Id and String use the definitions above. Each step identifier names a step within the procedure. The order of the identifiers is mandatory. Completion states an observable condition. A trace satisfies the procedure only when every required step occurs in order and the completion condition holds. A report alone cannot establish that the steps occurred. Contradictory mandatory ordering makes a procedure impossible to satisfy.

```text
procedure source-review steps check-source then record-finding complete-when "finding recorded"
```

```text
Procedure source-review
  check-source → record-finding → finding recorded
```

Mira checks the source, then records the finding. The finding is recorded, so this trace satisfies the procedure. Jules can perform the same steps if qualified. The declaration and completion condition stay the same.

### Counterexamples
- `record-finding → check-source` produces the same report but violates the required order.
- `record-finding` omits the required source check, even if the finding is recorded.
- `check-source → record-finding` follows the order, but the save fails and no finding is recorded. The completion condition is false, so the trace does not satisfy the procedure.
- With no performer or trace, the procedure remains defined. Its performance is unknown.
- `procedure source-review steps source-analysis complete-when "finding recorded"` names expertise as a step and leaves out the required sequence. It is readable but does not satisfy the declared procedure.
- Requiring both check-source before record-finding and record-finding before check-source makes the ordering impossible. Resolve the conflicting requirements before relying on the procedure.

A procedure declaration does not assign responsibility, identify a performer or establish expertise, tool access, procedural readiness or decision authority. Evidence for each must be supplied separately. An explicit denial contradicts the corresponding claim. Missing evidence leaves it unknown.
