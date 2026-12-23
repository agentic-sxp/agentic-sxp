# Worked examples

<!-- repository-only -->
On a small screen, [read these examples in the guide](https://agentic-sxp.github.io/agentic-sxp/examples.html) to see the tables one row at a time.
<!-- /repository-only -->

## Minimal assignment

<!-- declarations -->
- `role review owns "report unsupported claims" within "draft review"`
- `agent a1 kind human named "a1"`
- `agent a1 performs review`

**Result.** The assignment is valid. Under [§3.1 Assignment](https://agentic-sxp.github.io/agentic-sxp/agent.html#agent-grammar), `a1` identifies an agent and `review` identifies a [role](https://agentic-sxp.github.io/agentic-sxp/role.html#role-grammar). The agent owes the report. Permission to publish remains unknown.

**Error case.** Replace the last line with `agent a1 performs a1`. The grammar accepts the identifier, but [reference resolution](https://agentic-sxp.github.io/agentic-sxp/conventions.html#names) fails. The only declaration of `a1` identifies an agent.

## Viewing and recording in one console

The same clerk and payroll console are used in each case. The first three declarations identify the clerk, the viewing operation and access to it.

- `agent clerk kind human named "Payroll clerk"`
- `tool view-decision operation "view decision" input "payroll entry ID" result "manager decision"`
- `agent clerk has-access view-decision`

The console changes in three stages.

1. **View only.** This version of the console offers only the viewing operation. It cannot record a decision.
2. **Recording operation added.** Keep the stage 1 declarations and add `tool record-decision operation "record a supplied decision" input "payroll entry ID and manager decision" result "receipt"`. No access declaration names this tool, so the clerk’s access to it is unknown. Absence of a declaration is not denial.
3. **Access granted.** Keep the stage 2 declarations and add `agent clerk has-access record-decision`. The clerk may attempt this operation. This grants no authority to approve the payroll entry and does not show that recording succeeded.

As an alternative to stage 3, `agent clerk has-no-access record-decision` explicitly denies the clerk’s access to the stage 2 tool. It does not change the view operation or establish approval authority.

[Back to §5.1 Tool grammar](https://agentic-sxp.github.io/agentic-sxp/tool.html#tool-grammar)

[Declarations by clause](https://agentic-sxp.github.io/agentic-sxp/examples.html#declaration-reference) · [Relationship variants](https://agentic-sxp.github.io/agentic-sxp/examples.html#relationship-baseline) · [Eligibility calculator](https://agentic-sxp.github.io/agentic-sxp/examples.html#integrated-consistency-report) · [Access and authority](https://agentic-sxp.github.io/agentic-sxp/examples.html#authority-example) · [Scope changes](https://agentic-sxp.github.io/agentic-sxp/examples.html#loan-scope)

<a name="keep-the-cases-separate"></a>

## Independent cases

Each case starts with its own declarations. Identifiers have meaning only within that set.

- **Draft review.** [Agent a1 reports unsupported claims](https://agentic-sxp.github.io/agentic-sxp/examples.html#role-example). Approval remains unknown.
- **Policy R · Combined rights.** Human agent a1 may approve and has recorder access. Human agent a2 proposes the article. Its recorder access and decision rights remain unknown.
- **Policy S · Separate rights.** [Human agent a1 may approve but lacks access](https://agentic-sxp.github.io/agentic-sxp/examples.html#what-changes-with-access). Software agent s2 has access and an explicit denial of approval.

<a name="why-would-an-editor-wait"></a>

## Publication prerequisites

Policy R applies the approval-review procedure to the release-approval role. For article A revision 1, attempting approval through the recorder requires all four facts below. This policy adds a local condition to the ASXP declarations. It accepts a prior check by any performer.

<a name="integrated-consistency-report"></a>

### Eligibility under Policy R

The [complete declaration set](integrated-declaration.txt) establishes the first three conditions for a1. The fourth needs a record of execution.

1. **Expertise.** `can-apply source-analysis` establishes the skill under [§4.1](https://agentic-sxp.github.io/agentic-sxp/skill.html#skill-grammar).
2. **Access.** `has-access approval-recorder` states the means under [§5.1](https://agentic-sxp.github.io/agentic-sxp/tool.html#tool-grammar). A service outage could still prevent execution.
3. **Authority.** The [§7.1 grant](https://agentic-sxp.github.io/agentic-sxp/authority.html#authority-grammar) covers publication of article A revision 1 within editorial release.
4. **Readiness.** The approval-review declaration puts the source check first under [§6.1](https://agentic-sxp.github.io/agentic-sxp/procedure.html#procedure-grammar). No trace in the declaration shows that anyone performed it.

**Result.** Eligibility is unknown. A timestamped check for this revision before the attempt supplies the missing evidence. Evidence of a skipped check makes the attempt ineligible.

<!-- desk-policy -->

[All explicit combinations](https://agentic-sxp.github.io/agentic-sxp/examples.html#interaction-cases) · [Declaration map](https://agentic-sxp.github.io/agentic-sxp/examples.html#editorial-example)

<a name="test-one-change"></a>

### Independent changes

Baseline for each change below: the declarations plus a trace showing that a1 checked the source before the attempt. All four conditions hold.

- **Remove the whole enabling reference.** [§8.1 EnablingReference](https://agentic-sxp.github.io/agentic-sxp/enabling-skill.html#enabling-skill-grammar) is optional. SkillUse and Access remain declared, so eligibility is unchanged. Removing only its required `because` explanation is invalid. See [Enabling skill errors](https://agentic-sxp.github.io/agentic-sxp/examples.html#enabling-skill-errors).
- **Remove access evidence.** Silence leaves access unknown. Replace the grant of access with an explicit denial instead and the attempt fails the policy. Source analysis cannot restore access.
- **Record first.** A later check cannot repair the reversed trace. Even a receipt leaves [6.1 Procedure](https://agentic-sxp.github.io/agentic-sxp/procedure.html#procedure-grammar) unsatisfied. The prior check was absent at the time of recording.
- **Change the performer.** Assign release approval to a2 under [3.1 Assignment](https://agentic-sxp.github.io/agentic-sxp/agent.html#agent-grammar). The [2.1 outcome](https://agentic-sxp.github.io/agentic-sxp/role.html#role-grammar) and procedure survive. a2 already has the skill. Neither a1’s access nor the grant for a1 transfers. The earlier source check remains evidenced. It says nothing about who may decide. Eligibility for a2 remains unknown.
- **Change the revision.** Keep the same declarations. [7.1 Authority](https://agentic-sxp.github.io/agentic-sxp/authority.html#authority-grammar) covers revision 1 alone. Without further evidence, revision 2 authority is unknown. The role and the trace still concern revision 1.

<a name="trace-evidence"></a>

### Order and completion

A trace of `check-source → record-decision` with a saved decision satisfies the procedure. Reversing the steps fails even with a receipt. The declaration specifies the order and supplies no execution trace.

<a name="change-the-policy"></a>

### Alternative eligibility rule

**Illustrative exchange.** Two independent interpreters receive the [Policy R declarations](integrated-declaration.txt) with one replacement. Substitute the following line for the positive skill claim about a1. Both also receive evidence of a prior source check for article A revision 1.

<!-- declarations -->
- `agent a1 cannot-apply source-analysis`

| Interpretation | System 1 | System 2 |
| --- | --- | --- |
| [Expertise status](https://agentic-sxp.github.io/agentic-sxp/interpretation.html#scope) | Denied | Denied |
| Other conditions | Access, authority and prior check confirmed | Access, authority and prior check confirmed |
| Local rule | Policy R requires all four conditions | Only access, authority and the prior check are required |
| Eligibility | Ineligible | Eligible for an attempt |

The [protocol comparison](https://agentic-sxp.github.io/agentic-sxp/protocol.html#agreement-across-systems) shows agreement on every declared fact. The difference comes from the expertise requirement. Neither result proves execution. These are expected interpretations, not measurements of deployed systems.

<a name="editorial-example"></a>

## Policy R declaration map

Both human agents can apply `source-analysis`. Each human agent performs a different role, and each role owns a distinct outcome.

<!-- map-facts-start -->

### Agent a2 · editorial review

- **Role performed:** `article-proposal`
- **Role owns:** proposal for article A within editorial review
- **Shared skill:** can apply `source-analysis`
- **Unknown:** access to `approval-recorder` and authority to approve publication of article A revision 1 within editorial release

### Agent a1 · editorial release

- **Role performed:** `release-approval`
- **Role owns:** approval decision for article A revision 1 within editorial release
- **Shared skill:** can apply `source-analysis`
- **Access:** a1 can use `approval-recorder` to record a supplied decision. The tool accepts the decision, revision and scope as input and returns a receipt. This declaration does not show successful use.
- **Authority:** may approve publication of article A revision 1 within editorial release
- **Enabling explanation:** source analysis informs the decision supplied to the recorder

### Policy R · separate approval procedure

- Applies `approval-review` to the `release-approval` role. The role assignment alone specifies no procedure.
- **Required order:** `check-source`, then `record-decision`
- **Completion:** both steps occur in order and the decision is recorded.
- **Readiness:** Policy R requires evidence of a source check by any performer for this revision before the approval attempt. The declarations show no execution, so readiness is unknown.

<!-- map-facts-end -->

[Declaration file](integrated-declaration.txt) · [Specification](specification.md)

![Policy R · Agents, roles, outcomes and approval procedure](diagrams/integrated.svg)

[Open the original vector diagram](diagrams/integrated.svg).

<a name="interaction-cases"></a>

## Eligibility matrix

**Policy R.** E = expertise, A = access, D = decision authority, R = readiness (prior source check). Y means yes and N means no. When evidence is absent, the condition is unknown. Any N defeats eligibility even when other facts are unknown. With no negative fact, one or more unknowns leave eligibility unknown. [Interactive calculation](https://agentic-sxp.github.io/agentic-sxp/examples.html#desk-policy).

- a2 performs `article-proposal`, which owns the proposal for article A within editorial review.
- a1 performs `release-approval`, which owns the approval decision for article A revision 1 within editorial release.

Both have source-analysis expertise. Only a1 has declared recorder access and a scoped grant. A prior source check for this revision may be supplied by any performer. If a2 performs `release-approval`, the role still owns the same approval decision; the check remains shared, but a2’s access and authority remain unknown, so a check alone leaves eligibility unknown. In the calculator, each selection replaces the selected evidence value rather than adding a second declaration.

| EADR | Eligibility and reason |
|---|---|
| YYYY | eligible · none |
| YYYN | ineligible · readiness |
| YYNY | ineligible · authority |
| YYNN | ineligible · authority, readiness |
| YNYY | ineligible · access |
| YNYN | ineligible · access, readiness |
| YNNY | ineligible · access, authority |
| YNNN | ineligible · access, authority, readiness |
| NYYY | ineligible · expertise |
| NYYN | ineligible · expertise, readiness |
| NYNY | ineligible · expertise, authority |
| NYNN | ineligible · expertise, authority, readiness |
| NNYY | ineligible · expertise, access |
| NNYN | ineligible · expertise, access, readiness |
| NNNY | ineligible · expertise, access, authority |
| NNNN | ineligible · expertise, access, authority, readiness |

Only YYYY permits an attempt. Omitting the optional enabling reference leaves that result unchanged. YYYN fails on readiness alone. With the check unstated, YYY plus an unknown leaves the attempt undecided.

<a name="pairwise-collision-review"></a>

## Invalid substitutions

Each row identifies a distinction and the result of substituting one concept for another. The [clause derivations](https://agentic-sxp.github.io/agentic-sxp/examples.html#concept-checks) cover [role](https://agentic-sxp.github.io/agentic-sxp/role.html#role-grammar), [agent](https://agentic-sxp.github.io/agentic-sxp/agent.html#agent-grammar), [skill](https://agentic-sxp.github.io/agentic-sxp/skill.html#skill-grammar), [tool](https://agentic-sxp.github.io/agentic-sxp/tool.html#tool-grammar), [procedure](https://agentic-sxp.github.io/agentic-sxp/procedure.html#procedure-grammar) and [authority](https://agentic-sxp.github.io/agentic-sxp/authority.html#authority-grammar).

| Pair | Distinction | Substitution and verdict |
|---|---|---|
| Role / Agent | Owned outcome vs performer | An agent ID cannot replace the owned outcome and boundary. |
| Role / Skill | Responsibility vs expertise | A skill cannot own the result. |
| Role / Tool | Responsibility vs operation | A tool operation cannot declare responsibility. |
| Role / Procedure | Outcome vs steps | A step sequence cannot assign ownership. |
| Role / Authority | Responsibility vs decision right | Responsibility for an outcome confers no decision right. |
| Agent / Skill | Performer vs expertise | A skill ID cannot identify the performer. |
| Agent / Tool | Performer vs operation | A tool ID cannot resolve an agent reference. |
| Agent / Procedure | Performer vs sequence | A sequence cannot identify a performer. A procedure can exist without an agent. |
| Agent / Authority | Identity vs decision right | Declaring an agent supplies no grant for that agent. |
| Skill / Tool | Expertise vs operation | A skill ID cannot resolve a tool reference. |
| Skill / Procedure | Expertise vs required steps | Expertise cannot supply a missing step. |
| Skill / Authority | Expertise vs decision right | Source-analysis expertise cannot establish authority to approve publication. |
| Tool / Procedure | Operation vs sequence | A tool cannot replace the required ordering. |
| Tool / Authority | Operation vs decision right | The tool defines the recording operation. An agent needs separate access to attempt it. Access grants no authority to approve publication. |
| Procedure / Authority | Ordering vs decision right | A completed review does not prove the approver was authorized. |

<a name="representation-and-variation-checks"></a>

## Representation changes

| Change | Consequence | Rule |
|---|---|---|
| Replace a1 with a2 as performer | Role and procedure unchanged. a2 retains declared expertise. Access and authority remain unknown until separately declared. | Assignment resolves agent and role only. |
| Reverse the arrow from a1 to release approval | The reversed arrow makes a role perform an agent. | Agent performs role. |
| Change only EnablingReference SkillRef to ToolRef. Keep source-analysis as the input reference. | The name fails ToolRef resolution. | source-analysis names a skill only, not a tool. |
| Keep the original production. Replace source-analysis with missing-skill. | The name fails SkillRef resolution. | missing-skill has no skill declaration. |
| Mark the all-yes example ineligible | The label contradicts the policy’s rule. | All four conditions hold. |
| Rename a1 and identifiers consistently | Same conclusions. | References preserve identity. |
| Reorder independent declarations | Same conclusions. | Reference resolution uses the declaration set. |
| Reverse check-source and record-decision | Procedure fails. | Required steps occur in order. |
| Successful recording by an explicitly unauthorized agent | Recording alone establishes no approval authority. | Access and authority are independent. |

<a name="round-trip-and-transfer"></a>

## Reconstruction from declarations

The [Policy R declarations](integrated-declaration.txt) identify the roles, performers, shared expertise, recorder, procedure and approval grant. They leave execution and a2’s access and approval right unknown. The [map](https://agentic-sxp.github.io/agentic-sxp/examples.html#editorial-example) preserves those distinctions.

<a name="a-second-domain"></a>

### Build authorization

For build 42 in staging, the steward role owns the release decision. Agent b1 performs that role. Agents b1 and b2 have signature verification expertise. Only b2 has access to a register that returns a decision receipt. Agent b1 has approval authority and an explicit access denial. Agent b2 has an explicit approval denial.

**Procedure.** Verify the signature before recording. Completion requires the receipt. Only the check is evidenced. The checker is unknown.

**Reassignment.** Replacing b1 with b2 changes the [assignment](https://agentic-sxp.github.io/agentic-sxp/agent.html#agent-grammar) alone. Both agents retain their expertise, access states and decision rights. Replacing the denial for b2 with a matching grant establishes permission. Adding the grant instead creates a conflict. Completion still requires recording after the check and a receipt.

<a name="concept-checks"></a>

## Clause derivations

This table applies the Policy R declarations to the [Specification](specification.md). Each row gives the
production, the supported fact and the closest challenge. Use the last column to find where a superficially similar claim fails.

| Concept | Derivation and supported fact | Challenge and verdict |
|---|---|---|
| Role | Role → role RoleId owns Outcome within Boundary. release-approval owns the scoped decision. | A bare role ID fails at owns. A tool as outcome is readable but does not name a result. |
| Agent | Agent → agent AgentId kind AgentKind named DisplayName; Assignment resolves agent and role. a1 performs release-approval. | A missing role is readable and fails resolution. No authority follows from assignment. |
| Skill | Skill → skill SkillId means Expertise; SkillUse resolves agent and SkillRef. Both agents can apply source-analysis. | A report in SkillRef fails resolution. SkillDenial contradicts the corresponding positive claim. |
| Tool | Tool → tool ToolId operation Operation input Input result Result; Access resolves agent and ToolRef. a1 has access. | SkillRef in the tool position fails resolution. A service outage prevents execution without revoking access. |
| Procedure | Procedure → procedure ProcedureId steps StepId then StepId complete-when Completion. Check precedes recording. | Reversed trace fails order; failed save fails completion even with correct order. |
| Authority | Authority → agent AgentId may-decide Decision on Subject within Scope. a1 may approve the stated revision in editorial release. | Missing scope fails at within. A grant for another revision does not establish this permission. |

The enabling reference derives from EnablingReference with a ToolRef and a
SkillRef. Omitting it leaves the independent declarations intact. None of the
declarations establishes actual execution. An explicit denial conflicts with
a grant for the same decision, subject and scope. No declaration order resolves
that conflict.

<a name="demonstration"></a>

## Disputed interpretation

A grant scoped to “only after checking the source” could express a decision limit or refer to a procedural step. The grammar supplies no evaluator for conditions inside free text.

**Counterexample.** Two traces show a prior check. In one, the approver checked the source. In the other, a different agent did. Policy R accepts both. A rule requiring the approver to check accepts only the first. A trace without an agent identifier would leave the second policy undecided.

[Find or open a project issue](https://github.com/agentic-sxp/agentic-sxp/issues) with the [procedure clause](https://agentic-sxp.github.io/agentic-sxp/procedure.html#procedure-grammar), the two traces and the proposed change to the protocol or local policy.

## Relationship baseline

Independent case using the [nine model relationships](https://agentic-sxp.github.io/agentic-sxp/model.html#relationship-map). The release policy applies procedure P to role R. Agents A and B are declared. B has no initial assignment, capability, access or grant on record.

1. A performs R.
2. R owns the publication decision for revision 1 of document D within editorial release.
3. A can apply skill S, source analysis.
4. Tool T records a supplied decision, revision and scope and returns a receipt.
5. A has access to T.
6. A’s use of T refers to S because source analysis informs the supplied decision.
7. P requires a source check followed by recording the decision.
8. P requires a recorded decision for completion.
9. A may approve publication of D, revision 1, within editorial release.

Each variation below starts from this baseline. The numbers also identify the rows in the [text equivalent](https://agentic-sxp.github.io/agentic-sxp/model.html#relationships-in-words).

### Assignment variants

[Baseline](https://agentic-sxp.github.io/agentic-sxp/examples.html#relationship-baseline) · R is initially assigned to A.

- Replace A with B in row 1. B owes the outcome in row 2. P still applies under the release policy. Rows 3, 5 and 9 still concern A. B’s expertise, access and approval right remain unknown.
- Remove row 1. R is vacant. The responsibility, procedure and A’s separate capabilities and rights remain defined.
- Assign B an additional approval duty. B still needs a matching approval grant. Renaming a duty cannot extend a grant.

### Access variants

[Baseline](https://agentic-sxp.github.io/agentic-sxp/examples.html#relationship-baseline) · A has skill S and access to tool T.

- Remove row 6, the optional enabling reference. SkillUse in row 3 and Access in row 5 remain, so expertise and access are unchanged. Deleting only the explanation from row 6 is invalid because the explanation is required when the reference is present.
- Retain row 6 and replace row 5 with an explicit denial. A lacks access to T. The reference cannot restore it.
- Replace S in row 6 with undeclared skill X. The reference fails resolution. Substituting P fails the type check.
- Replace row 6 with a claim that S grants A access to T. The grammar rejects this reversed grant. Access connects an agent to a tool.
- Remove row 3. A’s expertise becomes unknown. Replace row 3 with an explicit denial instead and the skill claim is denied. Row 5 still permits access in both cases. Row 6 cannot establish expertise.

### Procedure variants

[Baseline](https://agentic-sxp.github.io/agentic-sxp/examples.html#relationship-baseline) · Local policy requires procedure P for role R.

- Remove only the local policy connecting P to R. Both declarations remain valid. Assignment to R no longer establishes that P applies.
- Record the decision before checking the source. The receipt supports row 8 but the sequence violates row 7. P is incomplete.

### Authority variants

[Baseline](https://agentic-sxp.github.io/agentic-sxp/examples.html#relationship-baseline) · A may approve revision 1 of D within editorial release.

- Omit row 9. A’s right to approve is unknown. Replace it with a denial instead and the right is denied. Retain both the grant and denial and the conflict remains unresolved in either order.
- Change the requested revision to 2. The grant for revision 1 leaves approval of revision 2 unknown.
- After reassignment to B, grant B approval for D, revision 1, within editorial release. With no conflicting denial the grant settles authority. Under the [four conditions for an attempt](https://agentic-sxp.github.io/agentic-sxp/examples.html#integrated-consistency-report), B still needs expertise, access and evidence of the required prior check. A receipt alone supplies no grant.

<a name="what-changes-with-access"></a>

## Policy S access and authority

Article A, revision 1, editorial release. The [Policy S declarations](https://agentic-sxp.github.io/agentic-sxp/examples.html#authority-example) specify the same editing skill for human agent a1 and software agent s2, with separate access and decision rights.

| Agent | Recorder access | Approval |
| --- | --- | --- |
| a1 | Explicitly denied | Granted |
| s2 | Granted | Explicitly denied |

A receipt confirms recording. It cannot establish approval authority. To change a1’s access from explicitly denied to granted, replace `agent a1 has-no-access approval-recorder` with `agent a1 has-access approval-recorder`. Adding the grant while retaining the denial creates a conflict. Removing the denial for s2 without granting approval makes permission unknown. A grant for revision 1 leaves revision 2 undecided.

Under a different policy, recording may itself constitute approval. Restricting the recorder to authorized approvers can make the two rights coincide. Delegated entry of a prior decision would break that correspondence unless the policy excludes it.

In a separate draft review, a1 checks sources using fact-checking expertise and a source search tool, then records unsupported claims. The work establishes no approval right.

## Declaration reference

| Clause | Valid case | Failure cases |
| --- | --- | --- |
| §2 | [Role](https://agentic-sxp.github.io/agentic-sxp/examples.html#role-example) | [Invalid outcomes](https://agentic-sxp.github.io/agentic-sxp/examples.html#role-errors) |
| §3 | [Agent](https://agentic-sxp.github.io/agentic-sxp/examples.html#agent-example) | [Unresolved assignments](https://agentic-sxp.github.io/agentic-sxp/examples.html#agent-errors) |
| §4 | [Skill](https://agentic-sxp.github.io/agentic-sxp/examples.html#skill-example) | [Unsupported expertise](https://agentic-sxp.github.io/agentic-sxp/examples.html#skill-errors) |
| §5 | [Tool](https://agentic-sxp.github.io/agentic-sxp/examples.html#tool-example) | [Invalid access](https://agentic-sxp.github.io/agentic-sxp/examples.html#tool-errors) |
| §6 | [Procedure](https://agentic-sxp.github.io/agentic-sxp/examples.html#procedure-example) | [Trace violations](https://agentic-sxp.github.io/agentic-sxp/examples.html#procedure-errors) |
| §7 | [Authority](https://agentic-sxp.github.io/agentic-sxp/examples.html#authority-example) | [Scope and conflicts](https://agentic-sxp.github.io/agentic-sxp/examples.html#authority-errors) |
| §8 | [Enabling skill](https://agentic-sxp.github.io/agentic-sxp/examples.html#enabling-skill-example) | [Reference errors and denied claims](https://agentic-sxp.github.io/agentic-sxp/examples.html#enabling-skill-errors) |

Each group applies one [specification clause](specification.md). Groups are independent. Shared identifiers refer to the definitions linked within each group. A replacement describes an alternative declaration set. Only an explicit addition combines statements.

### Identifier syntax

Under the [identifier production](https://agentic-sxp.github.io/agentic-sxp/role.html#role-grammar), `review-2` is valid. The first character of `2-review` fails Letter. In `agent s1 performs file-check`, the literals are `agent` and `performs`. The two identifiers resolve against the [loan declarations](https://agentic-sxp.github.io/agentic-sxp/examples.html#the-handover-test).

<a name="role-example"></a>

### Role declarations

[Role grammar](https://agentic-sxp.github.io/agentic-sxp/role.html#role-grammar)

Agent identifiers use the [agent definitions](https://agentic-sxp.github.io/agentic-sxp/examples.html#agent-example).

<!-- declarations -->
- `role editorial-review owns "identification of unsupported claims" within "draft review"`
- `agent a1 performs editorial-review`

![a1 and then s2 perform the same editorial review role, which owns identification of unsupported claims](diagrams/relationship-1.svg)

```text
Before: a1
→ performs
→ editorial-review
→ owns
→ identification of
  unsupported claims

After: s2
→ performs
→ editorial-review
→ owns
→ identification of
  unsupported claims
```

Replacement assignment for the unchanged role

<!-- declarations -->
- `agent s2 performs editorial-review`

Replacing a1 with s2 leaves the role and outcome unchanged. Neither assignment establishes final publication approval. A name, a tool or a report alone cannot specify the outcome and boundary owned by a role.

<!-- declarations -->
- `role editorial-review owns "publication approval" within "release"`
- `role editorial-review owns "identification of unsupported claims" within "draft review"`

This pair conflicts. The same identifier cannot silently refer to both duties.

### Role errors

- `role a1` lacks the owned outcome and boundary. A name alone cannot declare a role.
- `role editor owns "spreadsheet" within "review"` names a tool rather than an outcome. State what result is owned.
- `role editor owns "review-report" within "review"` names a finished artifact without specifying the outcome it represents.
- `agent a1 performs missing-role` is readable but invalid when no such role is declared.
- `role editor owns "claim review" within "draft"` followed by `agent a1 performs editor` does not establish permission to approve publication. An explicit denial of that permission contradicts the permission claim. Without evidence, permission remains unknown.

A different outcome such as identifying outdated claims changes the obligation even if the performer stays the same. No enabler reference is required for a role declaration.

<a name="procedure-example"></a>

### Procedure declarations

[Procedure grammar](https://agentic-sxp.github.io/agentic-sxp/procedure.html#procedure-grammar)

<!-- declarations -->
- `procedure source-review steps check-source then record-finding complete-when "finding recorded"`

![Source review checks the source, records the finding and completes when the finding is recorded](diagrams/relationship-2.svg)

```text
Procedure
  source-review

check-source
→ record-finding
→ finding recorded
```

A source check followed by a confirmed save of the finding satisfies the procedure. The performer does not affect the required sequence.

**One identifier at two positions**

<!-- declarations -->
- `procedure double-check steps check-source then check-source complete-when "source checked"`

Both positions name one local step under [§1.1](https://agentic-sxp.github.io/agentic-sxp/conventions.html#names). [§6.1](https://agentic-sxp.github.io/agentic-sxp/procedure.html#procedure-grammar) permits the repetition. A single check omits the second occurrence even if the source is checked. Two ordered checks with the completion condition met satisfy the declaration:

<!-- declarations -->
- `check-source → check-source → "source checked"`

The protocol does not specify how execution events map to sequence positions, or how many log entries or tool invocations represent them.

**One identifier in two procedures**

<!-- declarations -->
- `procedure source-index steps check-source then add-entry complete-when "entry added"`

Each procedure names its steps in its own sequence under [§1.1](https://agentic-sxp.github.io/agentic-sxp/conventions.html#names) and [§6](https://agentic-sxp.github.io/agentic-sxp/procedure.html#procedure). Equal spellings in separate procedures imply neither shared execution nor equivalent implementation. In `source-index`, the check precedes `add-entry`; in `source-review`, it precedes `record-finding`.

### Procedure variation

As a separate declaration set, this valid procedure uses a single local step named `source-analysis`. It replaces the two-step `source-review` procedure above. The matching skill name elsewhere does not change the StepId's meaning.

<!-- declarations -->
- `procedure source-review steps source-analysis complete-when "finding recorded"`

With no performer or execution trace, this procedure remains defined and its performance is unknown.

### Procedure errors

**Malformed declaration.** `procedure source-review steps complete-when "finding recorded"` omits the required StepId and fails the Procedure production.

**Order violation.** In the original two-step `source-review` above, `record-finding → check-source` reverses the required order. `record-finding` alone omits the required source check from that same procedure.

**Completion failure.** In the original two-step `source-review` above, `check-source → record-finding` follows the order. If the save fails and no finding is recorded, its completion condition is false.

**Contradictory requirements.** Requiring both check-source before record-finding and record-finding before check-source makes the order impossible for the same two occurrences. Resolve the conflict before relying on the procedure.

A procedure declaration does not assign responsibility, identify a performer or establish expertise, tool access, procedural readiness or decision authority. Evidence for each must be supplied separately. An explicit denial contradicts the corresponding claim. Missing evidence leaves it unknown.

<a name="agent-example"></a>

### Agent declarations

[Agent grammar](https://agentic-sxp.github.io/agentic-sxp/agent.html#agent-grammar)

<!-- declarations -->
- `agent a1 kind human named "a1"`
- `agent s2 kind software named "s2"`
- `agent a1 performs editorial-review`

Using the [role declaration](https://agentic-sxp.github.io/agentic-sxp/examples.html#role-example), a1 performs editorial-review, which owns identification of unsupported claims. Replacing the assignment with `agent s2 performs editorial-review` makes s2 the performer of the same responsibility.

![a1 and s2 each perform the editorial review role with the same responsibility](diagrams/relationship-3.svg)

```text
a1
→ performs
→ editorial-review
→ owns
→ identification of
  unsupported claims

s2
→ performs
→ editorial-review
→ owns
→ identification of
  unsupported claims
```

These diagrams show separate assignments. If a1 instead performs a role that identifies outdated claims, the responsibility changes and a1's identity stays fixed. No publication approval follows from either assignment.

### Agent errors

- Two agents named "a1" can have IDs `a1-human` and `a1-system`. Use the intended ID. A display name alone cannot select one.
- `agent a1 performs missing-role` is readable but fails role resolution when that role is absent.
- `agent a1 performs spreadsheet` fails the role type rule when spreadsheet names only a tool.
- With agent and role declarations but no assignment, both remain defined. Similar names do not establish who performs the role.
- `agent a1 performs` lacks the required RoleRef. The assignment production cannot read it.
- `agent a1 kind robot named "a1"` uses an AgentKind outside the declared alternatives and fails the Agent production.

<a name="skill-example"></a>

### Skill declarations

[Skill grammar](https://agentic-sxp.github.io/agentic-sxp/skill.html#skill-grammar)

<!-- declarations -->
- `role clarify owns "clarification of decisions" within "editorial review"`
- `role record owns "recording decisions" within "editorial review"`
- `skill ambiguity-detection means "recognizing unclear meaning or decisions"`
- `agent facilitator kind human named "Facilitator"`
- `agent recorder kind software named "Recorder"`
- `agent facilitator performs clarify`
- `agent recorder performs record`
- `agent facilitator can-apply ambiguity-detection`
- `agent recorder can-apply ambiguity-detection`

Input: approval of wording only. The facilitator identifies unresolved scope. The recorder retains pending status for the publication decision. Validation of a single example likewise leaves acceptance of the full deliverable unknown.

![Facilitator and recorder both apply ambiguity detection, with clarification and recording as separate outcomes](diagrams/relationship-4.svg)

```text
facilitator
→ can apply
→ ambiguity-detection

recorder
→ can apply
→ ambiguity-detection

facilitator
→ asks for
  clarification

recorder
→ records the limited
  decision
```

The arrows to the skill show expertise. The separate outcomes follow from the team's role responsibilities. Neither agent gains acceptance authority. Remove only `agent recorder can-apply ambiguity-detection`. The shared Skill definition and facilitator's SkillUse remain, so the recorder's expertise is unknown rather than denied. Deleting the shared Skill definition instead would leave both agents' SkillUse references unresolved.

### Skill errors

- `agent facilitator can-apply review-report` fails reference resolution if review-report names only a report. A checklist or lookup operation likewise establishes no transferable expertise by itself.
- `agent recorder cannot-apply ambiguity-detection` explicitly contradicts a claim that the recorder can apply it. Silence leaves that claim unknown.
- An agent declared able to detect ambiguity but explicitly denied approval authority can identify an unclear decision. Claiming approval rights from the skill alone violates the separation of expertise and authority.
- A training package may describe ambiguity detection. Possessing the package alone does not establish that its holder can apply the skill.

<a name="tool-example"></a>

### Tool declarations

[Tool grammar](https://agentic-sxp.github.io/agentic-sxp/tool.html#tool-grammar)

Agent identifiers use the [agent definitions](https://agentic-sxp.github.io/agentic-sxp/examples.html#agent-example).

<!-- declarations -->
- `tool lookup operation "lookup editorial status" input "article ID" result "status"`
- `agent a1 has-access lookup`
- `agent s2 has-no-access lookup`

Fixed input A17, expected result “in review” on successful execution. This variation assumes equal expertise independently of the access statements. Reversing access changes only the permitted user.

![Lookup access moves from a1 to s2 while the other agent has no access](diagrams/relationship-5.svg)

```text
Before: a1
→ has-access
→ lookup

s2
→ has-no-access
→ lookup

After: s2
→ has-access
→ lookup

a1
→ has-no-access
→ lookup
```

Replacement access declarations

<!-- declarations -->
- `agent s2 has-access lookup`
- `agent a1 has-no-access lookup`

Access predicts who may attempt the lookup through this exposure. If the service is down, the access declaration still holds and a successful result cannot be claimed. Neither access nor a successful lookup assigns responsibility or decision authority. A real result requires evidence of execution.

### Tool errors

- Removing both access declarations leaves both agents' access unknown. Listing the tool grants neither access.
- `agent a1 has-access missing` fails reference resolution when missing is undeclared.
- `agent a1 has-access ambiguity-detection` fails when that ID names only a skill. Matching display names cannot resolve a tool reference.
- `skill ambiguity-detection has-tool lookup` cannot be read as a Tool or Access declaration. Skills do not own tools.
- `skill ambiguity-detection grants-access s2 lookup` fails the Skill production at grants-access. Access is declared for the receiving agent directly.
- A service outage contradicts a claim of successful execution for an attempted lookup during that outage. It does not revoke declared access.

<a name="authority-example"></a>

### Authority declarations

[Authority grammar](https://agentic-sxp.github.io/agentic-sxp/authority.html#authority-grammar)

**Policy S · Article A · Revision 1 · Editorial release**

Human agent a1 and software agent s2 share an editing skill. Their recorder access and decision rights differ.

<!-- declarations -->
- `agent a1 kind human named "a1"`
- `agent s2 kind software named "s2"`
- `skill editing means "evaluate editorial changes"`
- `agent a1 can-apply editing`
- `agent s2 can-apply editing`
- `tool approval-recorder operation "record supplied decision" input "decision, article revision, release scope" result "receipt identifying recorded decision"`
- `agent a1 may-decide "approve publication" on "article A revision 1" within "editorial release"`
- `agent s2 may-not-decide "approve publication" on "article A revision 1" within "editorial release"`
- `agent a1 has-no-access approval-recorder`
- `agent s2 has-access approval-recorder`

Under Policy S, a1 may approve that revision for editorial release and lacks access to the approval recorder. s2 can use the tool and is expressly denied the approval.

![Policy S · a1 may approve the revision without recorder access, while s2 has recorder access and is denied approval](diagrams/relationship-7.svg)

```text
a1
→ may decide
→ approve publication
→ article A revision 1
→ editorial release

a1
→ has no access
→ approval-recorder

s2
→ may not decide
→ approve publication
→ article A revision 1
→ editorial release

s2
→ has access
→ approval-recorder
```

Vary only access and authority. The editing skill stays fixed.

| Tool access | Approval authority | Result |
| --- | --- | --- |
| Yes | Yes | May approve and has this means to record it. |
| Yes | No | Could submit the operation. Approval is unauthorized. |
| No | Yes | May decide. Cannot record the decision through this tool. |
| No | No | Neither permission nor this means is present. |

### Authority errors

- Permission for revision 1 cannot authorize revision 2 after substitution. A new grant is needed for revision 2.
- Adding a denial for a1's identical decision, subject and scope creates a conflict. Reversing the declarations leaves the conflict unchanged. If a stated policy resolves it, identify that policy and apply it in either order. Otherwise ask the policy owner to decide.
- `agent a1 may-decide "approve publication" on "article A revision 1"` lacks the required scope and fails the Authority production.
- A grant to approve wording cannot establish a grant to approve publication. A recorder exposing the recording operation cannot supply the missing grant.
- With no grant or denial for a decision, permission is unknown. An explicit denial contradicts it.

Renaming the agents or applying the same scoped decision to an exhibition leaves the access and authority distinction unchanged. Changing only access changes the means of recording, while changing only authority changes the right to decide.

<a name="enabling-skill-example"></a>

### Enabling skill declarations

[Enabling skill grammar](https://agentic-sxp.github.io/agentic-sxp/enabling-skill.html#enabling-skill-grammar)

<!-- declarations -->
- `agent a1 kind human named "a1"`
- `skill ambiguity-detection means "recognizing unclear meaning or decisions"`
- `tool lookup operation "lookup editorial status" input "article ID" result "status"`
- `agent a1 can-apply ambiguity-detection`
- `agent a1 has-access lookup`
- `agent a1 uses lookup enabled-by ambiguity-detection because "recognizing ambiguous status labels helps a1 interpret the returned status"`

For article A17, a1 can use the skill to notice that “in review” leaves the next decision unclear. The access declaration permits the lookup attempt. Whether the service returns a result requires execution evidence.

![a1 has lookup access and ambiguity detection expertise and uses that expertise with lookup](diagrams/relationship-6.svg)

```text
a1
→ has access
→ lookup

a1
→ can apply
→ ambiguity-detection

a1
→ uses lookup
  enabled by
→ ambiguity-detection
```

The first two arrows show separately declared access and expertise. The last arrow describes the connection on a1's use of lookup. Removing that line leaves the first two relationships unchanged.

### Valid enabling variations

**Optional reference.** Omit the final declaration. The description, expertise and access declarations remain valid and unchanged. EnablingReference is recommended to relate the skill to the tool use, but is not required for either independent claim.

**Shared skill.** Add a second agent that can apply the same skill.

<!-- declarations -->
- `agent s2 kind software named "s2"`
- `agent s2 can-apply ambiguity-detection`

This shares the skill declaration. Whether s2 has access to `lookup` is unknown, and no authority for s2 is declared here. Neither fact is an explicit denial.

**Second tool.** Keep `lookup` and its existing access declaration. Declare another tool for the same operation, then change only the ToolRef in the EnablingReference.

<!-- declarations -->
- `tool lookup-alt operation "lookup editorial status" input "article ID" result "status"`
- `agent a1 uses lookup-alt enabled-by ambiguity-detection because "recognizing ambiguous status labels helps a1 interpret the returned status"`

This reference does not change a1's access to `lookup`. Access to `lookup-alt` remains unknown until separately declared.

### Enabling skill errors

**Unresolved reference.** Replacing `ambiguity-detection` in the reference with `missing-skill` has valid syntax, but the SkillRef does not resolve. A declared procedure ID in that position fails the SkillRef type rule.

**Explicit denial.** Replacing `has-access` with `has-no-access` leaves the reference valid and explicitly denies access. The enabling reference does not grant access.

**Unsupported expertise.** Replacing `can-apply` with `cannot-apply` explicitly denies the skill. Tool access cannot establish expertise.

**Invalid syntax.** `skill ambiguity-detection has-tool lookup` and `skill ambiguity-detection grants-access a1 lookup` fail the Skill production where `means` is required. Neither fragment contains the required token. A Skill declaration cannot supply Access.

**Missing explanation.** Keep the EnablingReference but delete `because` and its explanation. The declaration is incomplete because EnablingReference requires that explanation. This differs from omitting the whole optional reference.

### Three verdicts
Omission is valid. A nonexistent skill fails resolution. The unsupported grant `skill ambiguity-detection grants-access a1 lookup` fails syntax. In all three cases, the independent access declaration determines what is known about access.

## Access diagnostics

The [enabling declaration](https://agentic-sxp.github.io/agentic-sxp/examples.html#enabling-skill-example) supplies all references. Each replacement affects only the access statement.

- `agent a1 has-access lookup` fits [Access](https://agentic-sxp.github.io/agentic-sxp/tool.html#tool-grammar) and resolves both identifiers. a1 has declared access. Runtime availability and approval remain unknown.
- `agent a1 has-access` fails Access at the required ToolRef.
- `agent a1 has-access missing` fits Access but no tool named missing exists.
- `agent a1 has-access ambiguity-detection` fits Access but names a skill where a tool is required.
- `skill ambiguity-detection has-tool lookup` and `skill ambiguity-detection grants-access a1 lookup` each fail [Skill](https://agentic-sxp.github.io/agentic-sxp/skill.html#skill-grammar) where it requires `means`. Neither can match Access, which starts with `agent`.

In the failed trials the replacement supplies no usable access evidence. The retained explanation cannot repair the declaration. Omit the line altogether and access is unknown. Replace it with `agent a1 has-no-access lookup` and access is denied even though the explanation remains.

## Approval diagnostics

Each change applies independently to the [Policy S declarations](https://agentic-sxp.github.io/agentic-sxp/examples.html#authority-example). The recorder and both agent definitions remain fixed.

| Change | First check that matters | What survives |
| --- | --- | --- |
| Delete the scope from a1’s grant | Authority requires `within` and Scope after Subject. The sentence is incomplete. | The lack of recorder access is still explicit. |
| Replace a1’s identifier with undeclared `x9` | Syntax fits, but AgentId has no target. | The line grants a1 nothing. s2 still has access. |
| Use `approval-recorder` as AgentId | That name identifies a tool only. AgentId needs an agent. | The operation remains defined. |
| Omit a1’s grant | No declaration establishes the right or its denial. | The permission is unknown. |
| Replace `may-decide` with `may-not-decide` | AuthorityDenial names the same decision, subject and scope. | The permission is denied. |
| Add that denial alongside the original grant | Two applicable declarations conflict in either order. | Neither overrides the other by position. |
| Ask about revision 2 instead | The subject differs from the grant. | Revision 1 remains covered. Revision 2 is unknown. |

A receipt for s2 establishes successful recording. The explicit denial still applies. Recording supplies no evidence of permission to decide.

<a name="museum-loan"></a>

## Loan scope and dispatch

Loan 17 uses the [file review declarations](https://agentic-sxp.github.io/agentic-sxp/examples.html#the-handover-test) and [seasonal terms](https://agentic-sxp.github.io/agentic-sxp/examples.html#museum). Local policy requires the check-loan procedure for the file-check role. Recording an empty list at 09:00 and comparing the documents at 09:05 violates the order. Reversing those times satisfies the procedure if the saved list records the comparison. Neither trace establishes approval or dispatch rights.

<a name="what-if-finch-gets-the-final-say"></a>

### Transfer of approval

With only the assignment and archive access, s1’s permission is unknown. The spring denial makes it explicitly negative. Adding a matching grant creates a [conflict](https://agentic-sxp.github.io/agentic-sxp/interpretation.html#scope). Transfer to s1 alone requires a policy change. Replace the denial for s1 with a grant and the grant for h1 with a denial. Assign the approval duty separately.

<a name="a-painting-goes-on-loan"></a>

### Document review and loan approval

**Policy.** The file review covers missing documents. Only human agent h1 may approve loan 17 for spring. Approval and dispatch are separate decisions.

**Input and result.** An insurance quote alone produces a missing-certificate finding. A valid certificate clears that finding. Completion requires comparison followed by recording, even for an empty list. A blank form proves neither step. Declining a loan does not invalidate a completed check.

<a name="the-handover-test"></a>

### Reassignment

<!-- declarations -->
- `role file-check owns "report missing documents" within "collection loans"`
- `agent s1 kind software named "s1"`
- `agent s1 performs file-check`

Replacing the original performer with the software agent changes the assignment. The procedure, role and decision rights remain fixed. A duplicate role identifier prevents unique resolution. An archive outage affects execution without invalidating the assignment. Accepting a quote as proof of insurance produces an incorrect result even when retrieval succeeds.

<a name="challenge-a-clause"></a>

### Subject identity and scope

Two alternative grants for the same agent h1 and loan 42 illustrate the [authority rule](https://agentic-sxp.github.io/agentic-sxp/authority.html#authority-grammar).

<!-- declarations -->
- `agent h1 kind human named "h1"`
- `agent h1 may-decide "approve" on "loan 42" within "spring exhibition"`

For an autumn exhibition, the spring grant no longer matches. Permission is unknown without further declarations.

<!-- declarations -->
- `agent h1 kind human named "h1"`
- `agent h1 may-decide "approve" on "loan 42" within "permanent collection"`

The second grant applies across seasons if the collection and loan identity remain fixed. A change of dates may create a new loan under local policy even when the number stays the same. Explicit revision identifiers can distinguish those subjects at the cost of renewing grants after minor edits.

### Loan scope

Loan 17 retains its identity when the season changes. Its approval terms apply only to spring. Loan 42 above illustrates a different scope.

<a name="museum"></a>

### Seasonal applicability

The [file review](https://agentic-sxp.github.io/agentic-sxp/examples.html#the-handover-test) uses the following independent statements about expertise, access, procedure and approval.

<!-- declarations -->
- `skill insurance-check means "tell a certificate of cover from a quote"`
- `agent s1 can-apply insurance-check`
- `tool archive operation "retrieve attachments" input "request number" result "attached files"`
- `agent s1 has-access archive`
- `agent s1 uses archive enabled-by insurance-check because "recognizing a quote helps s1 choose the certificate among the attachments"`
- `procedure check-loan steps compare then record-gaps complete-when "result saved in the loan file"`
- `agent h1 kind human named "h1"`
- `agent h1 may-decide "approve" on "loan 17" within "spring exhibition"`
- `agent s1 may-not-decide "approve" on "loan 17" within "spring exhibition"`

Recording before comparison violates the sequence. A successful retrieval cannot show whether the result was checked. The enabling reference explains document selection without granting access. Removing the denial leaves s1’s approval right unknown from these statements alone.

| Subject | Spring | Autumn |
| --- | --- | --- |
| File review | s1 | s1 |
| h1’s approval right | Granted | Unknown |
| s1’s approval right | Denied | Unknown |

The file-check duty covers all collection loans. Both decision statements apply only to spring. Neither statement grants dispatch rights. [Loan 42](https://agentic-sxp.github.io/agentic-sxp/examples.html#challenge-a-clause) is a separate subject.
