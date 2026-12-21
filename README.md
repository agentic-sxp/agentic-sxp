# ASXP

ASXP is a proposed abstract protocol for describing work among human and software agents. It separates access to an operation from authority to decide. Read the [Proposal](proposal.md), [Conceptual model](model.md), [Specification](specification.md) and [Worked examples](consistency.md).

## The protocol in one view

Follow one piece of work from assignment to decision. In this **Draft review** case, Mira checks a draft for unsupported claims. A reader can reconstruct the work by asking six questions.

1. **What result is owed?** The [editorial-review role](#role) owns the identification of unsupported claims within draft review. The duty survives a change of editor.
2. **Who does the work?** The [agent Mira](#agent) performs that role. A human or a software system can be an agent.
3. **What expertise helps?** Mira can apply the [fact-checking skill](#skill). She could use the same expertise on another assignment.
4. **What can she operate?** She has access to a [source-search tool](#tool). The optional [enabling skill reference](#enabling-skill) explains how fact-checking guides her search. The explanation cannot give her access.
5. **How does the work finish?** The [editorial procedure](#procedure) requires checking the source before recording the finding. Completion requires a recorded finding.
6. **May Mira approve publication?** We still need an [authority declaration](#authority) covering the decision, subject and scope. Nothing in this review case grants or denies that right.

ASXP is vendor-neutral. The same questions apply to a lab technician recording a calibration and a supervisor signing a safety report. The declarations describe work without requiring AI. To establish enforcement, current tool availability or completion, a reader needs evidence from the system doing the work.

<a name="start-here"></a>

## Reference lookup

Find a declaration by the question it answers. Use the [clause directory](specification.md#clause-directory) to check names or diagnose a disputed reading.

| Question | Rules and examples | Grammar |
| --- | --- | --- |
| What outcome does the role own? | [Role](#role) | [Grammar](#role-grammar) |
| Which steps must happen, and in what order? | [Procedure](#procedure) | [Grammar](#procedure-grammar) |
| Who performs the role? | [Agent](#agent) | [Grammar](#agent-grammar) |
| What expertise can the agent apply? | [Skill](#skill) | [Grammar](#skill-grammar) |
| What operation can the agent access? | [Tool](#tool) | [Grammar](#tool-grammar) |
| How does expertise help the agent use a tool? | [Enabling skill](#enabling-skill) | [Grammar](#enabling-skill-grammar) |
| Who may make the decision? | [Authority](#authority) | [Grammar](#authority-grammar) |

[Integrated editorial example and consistency report](consistency.md#editorial-example) · [Declaration](integrated-declaration.txt)

## Role
A role owns a named outcome within a stated boundary. Its identity survives a change of performer.

An agent performs the role. The role itself does not identify a person, a tool or a finished report. Responsibility for an outcome does not establish expertise, tool access, procedural readiness or decision authority.

**Boundary test.** Keep the identifier and change the outcome from unsupported claims to outdated claims. Replacing the old declaration changes the duty. Retaining both creates a conflict. Swapping the performer does neither.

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
Whitespace separates tokens. Identifiers start with a letter and may contain letters, digits and hyphens. Double quotes delimit nonempty outcome and boundary text. Quotes and newlines cannot occur inside that text.

RoleId names one role within the declaration set. Outcome and Boundary name the result and its scope. References must resolve to one declaration. Two different duties under the same RoleId conflict. Use distinct scoped identifiers or resolve the conflicting declarations before relying on the reference.

```text
role editorial-review owns "identification of unsupported claims" within "draft review"
agent mira performs editorial-review
```

![Mira and then Jules perform the same editorial review role, which owns identification of unsupported claims](diagrams/relationship-1.svg)

```text
Before: mira (Mira) → performs → editorial-review → owns → identification of unsupported claims
After:  jules (Jules) → performs → editorial-review → owns → identification of unsupported claims
```

After the swap, the declaration remains unchanged and the assignment is: 

```text
agent jules performs editorial-review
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
- `agent mira performs missing-role` is readable but invalid when no such role is declared.
- `role editor owns "claim review" within "draft"
agent mira performs editor` does not establish permission to approve publication. An explicit denial of that permission contradicts the permission claim. Without evidence, permission remains unknown.

A different outcome such as identifying outdated claims changes the obligation even if the performer stays the same. No enabler reference is required for a role declaration.

## Procedure
A procedure defines the steps required to carry out a routine, their order and the condition for completion. It exists before anyone is assigned. A skill can help someone perform a step. It cannot supply the step or its order.

**Boundary test.** Compare two identical reports. One writer checked the source before recording the finding. The other checked it afterwards. The final document cannot distinguish these traces, so the order must be stated independently.

### Procedure grammar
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

![Source review checks the source, records the finding and completes when the finding is recorded](diagrams/relationship-2.svg)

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

## Agent
An agent is a person or system that can perform a role. An assignment connects an agent to the role it performs. The agent has its own identity, and the role defines the responsibility. An assignment alone establishes no expertise, tool access, procedural readiness or decision authority.

**Boundary test.** Suppose a second person named Mira joins the desk. A display name no longer singles out a performer. The assignment still identifies the original agent as long as its AgentId resolves uniquely.

### Agent grammar
```ebnf
Agent = "agent", AgentId, "kind", AgentKind, "named", DisplayName ;
AgentKind = "human" | "software" ;
DisplayName = String ;
Assignment = "agent", AgentId, "performs", RoleRef ;
```

AgentId, RoleRef and String use the definitions in Role. An AgentId identifies one agent in the declaration set. Display names may repeat. Each assignment must resolve its AgentId to one agent and its RoleRef to one role. A tool cannot serve as a role. A missing or ambiguous reference cannot establish an assignment.

```text
agent mira kind human named "Mira"
agent jules kind software named "Jules"
agent mira performs editorial-review
```

Using the Role declaration above, Mira performs editorial-review, which owns identification of unsupported claims. Replacing the assignment with `agent jules performs editorial-review` makes Jules the performer of the same responsibility.

![Mira and Jules each perform the editorial review role with the same responsibility](diagrams/relationship-3.svg)

```text
mira (Mira)   → performs → editorial-review → owns → identification of unsupported claims
jules (Jules) → performs → editorial-review → owns → identification of unsupported claims
```

These diagrams show separate assignments. If Mira instead performs a role that identifies outdated claims, the responsibility changes and Mira's identity stays fixed. No publication approval follows from either assignment.

### Counterexamples
- Two agents named "Mira" can have IDs `mira-human` and `mira-system`. Use the intended ID. A display name alone cannot select one.
- `agent mira performs missing-role` is readable but fails role resolution when that role is absent.
- `agent mira performs spreadsheet` fails the role type rule when spreadsheet names only a tool.
- With agent and role declarations but no assignment, both remain defined. Similar names do not establish who performs the role.
- `agent mira performs` lacks the required RoleRef. The assignment production cannot read it.

## Skill
A skill is reusable craft or knowledge an agent can apply well across roles. The skill is the expertise. The agent is the person or system applying it. A tool performs a defined operation on inputs. For example, a lookup can retrieve the wording of a decision from a log. Ambiguity detection is the craft of recognizing when that wording leaves the decision unclear. Instructions can teach the craft and a report can result from using it. Neither establishes the agent's expertise. A skill grants no decision authority.

**Boundary test.** Give the recorder the facilitator’s checklist. What changed? The recorder has instructions. Unless the declaration also supplies evidence of expertise, the ability to recognize ambiguity remains an open question.

### Skill grammar
```ebnf
Skill = "skill", SkillId, "means", Expertise ;
SkillId = Id ;
Expertise = String ;
SkillUse = "agent", AgentId, "can-apply", SkillRef ;
SkillRef = SkillId ;
SkillDenial = "agent", AgentId, "cannot-apply", SkillRef ;
```
Id, String and AgentId use the definitions above. A SkillId names one kind of expertise. Each SkillUse or SkillDenial must resolve its agent and skill references. A positive declaration asserts the agent can apply the skill. An explicit denial contradicts that claim. Without either declaration the claim is unknown. A reference to teaching instructions is welcome in accompanying documentation and is optional. These declarations do not assign roles or grant authority.

```text
role clarify owns "clarification of decisions" within "editorial review"
role record owns "recording decisions" within "editorial review"
skill ambiguity-detection means "recognizing unclear meaning or decisions"
agent facilitator kind human named "Facilitator"
agent recorder kind software named "Recorder"
agent facilitator performs clarify
agent recorder performs record
agent facilitator can-apply ambiguity-detection
agent recorder can-apply ambiguity-detection
```

The lead says “The wording looks good.” The facilitator and recorder both use ambiguity detection. “Wording” could mean the phrasing alone or the whole passage, and “looks good” could express favorable feedback or approval. The facilitator uses a log lookup to retrieve the statement, then asks “Which text do you mean, and what, if anything, are you approving?” The lookup retrieves text and cannot settle the intended meaning. The recorder logs the statement and keeps acceptance pending until the lead clarifies. If the lead confirms wording approval only, the recorder records that limited decision. If the lead says “The example is correct,” the facilitator asks whether the whole deliverable is accepted and the recorder records only the statement about the example, pending clarification of approval.

![Facilitator and recorder both apply ambiguity detection, with clarification and recording as separate outcomes](diagrams/relationship-4.svg)

```text
facilitator → can apply → ambiguity-detection
recorder    → can apply → ambiguity-detection
facilitator → asks for clarification
recorder    → records the limited decision
```

The arrows to the skill show expertise. The separate outcomes follow from the team's role responsibilities. Neither agent gains acceptance authority. Removing the recorder's skill declaration leaves its expertise unknown and leaves both roles and the facilitator's expertise intact.

### Counterexamples
- `agent facilitator can-apply review-report` fails reference resolution if review-report names only a report. A checklist or lookup operation likewise establishes no transferable expertise by itself.
- `agent recorder cannot-apply ambiguity-detection` explicitly contradicts a claim that the recorder can apply it. Silence leaves that claim unknown.
- An agent declared able to detect ambiguity but explicitly denied approval authority can identify an unclear decision. Claiming approval rights from the skill alone violates the separation of expertise and authority.
- A training package may describe ambiguity detection. Possessing the package alone does not establish that its holder can apply the skill.

## Tool
A tool provides a defined operation on inputs to produce a result. Agent access connects an agent to a tool. A tool can exist without an agent having access. Expertise describes what an agent can do well, and runtime availability describes whether the operation can actually run now.

**Boundary test.** Disconnect the lookup service for a minute. A declared user may still have access while every attempt fails. Restore the service and a user with an explicit access denial still lacks that access.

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
Id, String and AgentId use the definitions above. A ToolId names one operation with its input and result. Access and AccessDenial must resolve to an agent and a tool. An explicit denial contradicts access. Without either declaration access is unknown. A tool declaration alone grants nobody access. A skill describes expertise and cannot own a tool or grant access to an agent. The grammar has no production for either relationship.

```text
tool lookup operation "lookup editorial status" input "article ID" result "status"
agent mira has-access lookup
agent jules has-no-access lookup
```

Mira and Jules both know how to interpret editorial status. For article A17 the lookup would return “in review” if executed successfully. Before the swap only Mira has access. After the swap only Jules has access. The operation and input stay fixed.

![Lookup access moves from Mira to Jules while the other agent has no access](diagrams/relationship-5.svg)

```text
Before: mira  → has-access    → lookup
        jules → has-no-access → lookup
After:  jules → has-access    → lookup
        mira  → has-no-access → lookup
```

After the swap use these declarations in place of the earlier access declarations.

```text
agent jules has-access lookup
agent mira has-no-access lookup
```

Access predicts who may attempt the lookup through this exposure. If the service is down, the access declaration still holds and a successful result cannot be claimed. Neither access nor a successful lookup assigns responsibility or decision authority. A real result requires evidence of execution.

### Counterexamples
- Removing both access declarations leaves both agents' access unknown. Listing the tool grants neither access.
- `agent mira has-access missing` fails reference resolution when missing is undeclared.
- `agent mira has-access ambiguity-detection` fails when that ID names only a skill. Matching display names cannot resolve a tool reference.
- `skill ambiguity-detection has-tool lookup` cannot be read as a Tool or Access declaration. Skills do not own tools.
- `skill ambiguity-detection grants-access jules lookup` fails the Skill production at grants-access. Access is declared for the receiving agent directly.
- A service outage contradicts a claim of successful execution for an attempted lookup during that outage. It does not revoke declared access.

## Authority
Authority is an agent's right to make a named decision within a stated scope. It identifies the decision and its subject. Tool access supplies a means to record an operation. Expertise, role assignment and a successful operation alone establish no right to decide.

In the **Split desk** case both editorial agents have equal editing expertise. The [Release desk](consistency.md#editorial-example) has a different policy. Keep the two sets of declarations separate. The approval recorder is a tool that records a supplied decision for an article revision and release scope. Its result is a receipt identifying the recorded decision. Recording does not itself authorize approval.

```text
tool approval-recorder operation "record supplied decision" input "decision, article revision, release scope" result "receipt identifying recorded decision"
```

The example treats access to this recorder as the means to submit a record. Its receipt establishes recording only. The fictional policy separately determines who may decide.

**Boundary test.** A grant can be narrower than the job title. A person authorized to approve one revision may be unable to enter it. Another person may enter it without permission to decide. Follow the [diagnostic cases](interpretation.md#audit) to see which words change the verdict.

### Authority grammar
```ebnf
Authority = "agent", AgentId, "may-decide", Decision, "on", Subject, "within", Scope ;
AuthorityDenial = "agent", AgentId, "may-not-decide", Decision, "on", Subject, "within", Scope ;
Decision = String ;
Subject = String ;
Scope = String ;
```
AgentId and String use the definitions above. Each AgentId must resolve to one agent. Decision, Subject and Scope identify the permitted decision and its limits. A grant applies only to the stated combination. An explicit denial contradicts permission for that combination. Without either, permission is unknown. A grant and denial for the same combination conflict. Apply a resolution rule only if one is explicitly stated and applicable. Otherwise report the conflict for a decision. Declaration order alone supplies no precedence.

<a name="authority-example"></a>

**Split desk · Article A · Revision 1 · Editorial release**

```text
agent mira may-decide "approve publication" on "article A revision 1" within "editorial release"
agent jules may-not-decide "approve publication" on "article A revision 1" within "editorial release"
agent mira has-no-access approval-recorder
agent jules has-access approval-recorder
```
At the Split desk, Mira may approve that revision for editorial release and lacks access to the approval recorder. Jules can use the tool and is expressly denied the approval.

![Split desk · Mira may approve the revision without recorder access, while Jules has recorder access and is denied approval](diagrams/relationship-7.svg)

```text
mira  → may decide     → approve publication → article A revision 1 → editorial release
mira  → has no access  → approval-recorder
jules → may not decide → approve publication → article A revision 1 → editorial release
jules → has access     → approval-recorder
```

The next table varies the Split desk facts hypothetically. Both agents retain the same editing expertise across all four cases. Holding other conditions fixed gives these results.

| Tool access | Approval authority | Result |
| --- | --- | --- |
| Yes | Yes | May approve and has this means to record it. |
| Yes | No | Could submit the operation. Approval is unauthorized. |
| No | Yes | May decide. Cannot record the decision through this tool. |
| No | No | Neither permission nor this means is present. |

The two cases with different answers appear side by side.

| Jules | Mira |
| --- | --- |
| Access yes, authority no | Access no, authority yes |
| Can submit the recording operation. Approval is unauthorized. | May approve the revision. Cannot record the decision through this tool. |

### Counterexamples
- Permission for revision 1 cannot authorize revision 2 after substitution. A new grant is needed for revision 2.
- “The wording looks good” concerns wording. It does not establish approval of publication.
- Adding a denial for Mira's identical decision, subject and scope creates a conflict. Reversing the declarations leaves the conflict unchanged. If a stated policy resolves it, identify that policy and apply it in either order. Otherwise ask the policy owner to decide.
- `agent mira may-decide "approve publication" on "article A revision 1"` lacks the required scope and fails the Authority production.
- A grant to approve wording cannot establish a grant to approve publication. A recorder exposing the recording operation cannot supply the missing grant.
- With no grant or denial for a decision, permission is unknown. An explicit denial contradicts it.

Renaming the agents or applying the same scoped decision to a museum exhibition leaves the access and authority distinction unchanged. Changing only access changes the means of recording, while changing only authority changes the right to decide.

## Enabling skill
An enabling skill is the expertise an agent can use to carry out a tool operation well. The reference belongs to the agent's use of the tool. Naming it helps a reader understand how the agent applies the craft. The reference is recommended and may be omitted. Expertise and access each need their own evidence. The reference grants neither access nor authority.

**Boundary test.** Ask what the extra line contributes. A reader who already knows the agent has access and expertise can now see why that expertise matters to the operation. Removing the explanation leaves both facts unchanged.

### Enabling skill grammar
```ebnf
EnablingReference = "agent", AgentId, "uses", ToolRef, "enabled-by", SkillRef, "because", Explanation ;
Explanation = String ;
```
AgentId, ToolRef, SkillRef and String use the definitions above. The agent, tool and skill references must each resolve to the corresponding declaration. The explanation describes how the skill helps the agent perform that operation. An EnablingReference is optional. Its presence does not establish SkillUse, Access, procedural readiness or Authority. An explicit denial of expertise or access contradicts a claim that the agent can use the tool with that skill. A missing declaration leaves that claim unknown. The grammar provides no way for a skill to own a tool or grant access.

<a name="enabling-skill-example"></a>

```text
agent mira kind human named "Mira"
skill ambiguity-detection means "recognizing unclear meaning or decisions"
tool lookup operation "lookup editorial status" input "article ID" result "status"
agent mira can-apply ambiguity-detection
agent mira has-access lookup
agent mira uses lookup enabled-by ambiguity-detection because "recognizing ambiguous status labels helps Mira interpret the returned status"
```

For article A17, Mira can use her skill to notice that “in review” leaves the next decision unclear. The access declaration permits the lookup attempt. Whether the service returns a result requires execution evidence.

![Mira has lookup access and ambiguity detection expertise and uses that expertise with lookup](diagrams/relationship-6.svg)

```text
mira → has access → lookup
mira → can apply → ambiguity-detection
mira → uses lookup enabled by → ambiguity-detection
```

The first two arrows show separately declared access and expertise. The last arrow describes the connection on Mira's use of lookup. Removing that line leaves the first two relationships unchanged.

### Counterexamples
- Omit the last declaration. The description remains valid and the stated expertise and access remain unchanged.
- Replace `ambiguity-detection` in the reference with `missing-skill`. The text is readable but the skill reference fails resolution. A procedure ID in that position also fails the skill type rule.
- Keep the reference and replace `has-access` with `has-no-access`. The reference resolves, but access is explicitly denied. Claiming the reference grants access is invalid.
- Keep access and replace `can-apply` with `cannot-apply`. The agent has access and is explicitly denied the skill. Access cannot establish expertise.
- Give Jules the same skill. This establishes no tool access or decision authority for Jules. `skill ambiguity-detection has-tool lookup` fails the Skill production at `has-tool`. `skill ambiguity-detection grants-access mira lookup` also fails at `grants-access`.
- Replace lookup with a second declared implementation of the same operation. The skill can be reused. Access to the second tool must be checked separately.

### Three verdicts
With the example above, omit the reference for a valid description. Point it to a nonexistent skill for a broken reference. Write `skill ambiguity-detection grants-access mira lookup` for an invalid grant that the grammar rejects. In all three cases, the independent access declaration determines what is known about access.
