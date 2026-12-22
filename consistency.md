# Worked examples
A van is waiting outside the museum. Finch, the program that took over Ana’s paperwork, reports that the file is complete. A driver points to the report. “So I can take *The Crossing*?”

[Follow the loan](#museum-loan) · [Try the Release desk exercise](#integrated-consistency-report) · [Challenge the policy](#demonstration)

<a name="museum-loan"></a>

## Can the painting leave?

Replay the [spring request](consistency.md#a-painting-goes-on-loan) before the curator decides. Give Finch the [file check](model.md), including the duty to report missing documents. Suppose we find these three lines among the museum’s declarations.

```text
agent finch performs file-check
agent finch has-access archive
agent kim may-decide "approve" on "loan of The Crossing" within "spring exhibition"
```

Look up each name. The [assignment](README.md#agent) points to a [role](README.md#role) that ends with the report. The [archive](README.md#tool) returns attachments. Even if Finch has the [skill](README.md#skill) to tell a quote from a certificate, these lines leave the driver three questions.

<figure class="loan">
<figcaption>The Crossing · What would settle each question?</figcaption>
<dl>
<dt>Was the file checked?</dt><dd>Look for a comparison followed by a saved result. An empty list alone could be a blank form.</dd>
<dt>Was the loan approved?</dt><dd>Ask what Kim decided. The grant tells us that Kim may say yes. Kim can still decline.</dd>
<dt>May I take it?</dt><dd>Find the museum’s rule for dispatch. Nothing here says who can release the painting.</dd>
</dl>
</figure>

Suppose the log shows that Finch saved an empty list at 09:00 and compared the documents at 09:05. The list happens to be right. The [required order](README.md#procedure) still failed. Swap the times and the check succeeds, assuming the saved list records that comparison. **Neither history gives the driver an answer about dispatch.**

### What if Finch gets the final say?

In the three lines above, Finch’s right to approve is unknown. Now include the museum’s [explicit exclusion](README.md#authority).

```text
agent finch may-not-decide "approve" on "loan of The Crossing" within "spring exhibition"
```

Finch now has an explicit **no** for spring. A board member proposes adding an otherwise identical line with `may-decide`. Under [§9.2](interpretation.md#scope) that would leave a conflict. One way to transfer approval to Finch alone would be to revise the curator-only policy, swap Finch’s denial for a grant and replace Kim’s grant with a denial. The museum would also need to assign the new duty. The file check can stay as it is.

Keep the original spring terms instead. [Move the exhibition to autumn](#museum). Both the permission and the exclusion lose their match. Should a postponement really give us two unknowns? [Compare a grant that follows the collection](consistency.md#challenge-a-clause) and try to name a case where that would give away too much.

## Why would an editor wait?


Mira may approve the article. She can use the recorder. Why would her team still hold the release?

At the **Release desk**, approval depends on a prior source check. The declaration tells us what must happen. It leaves out one critical piece of evidence.

<a name="integrated-consistency-report"></a>

## What evidence is missing?

The Release desk asks four questions before anyone attempts approval through the recorder. These are **local conditions**. ASXP supplies the vocabulary for stating the facts. The desk decides which facts it requires.

<!-- desk-policy -->

Read the [Release desk declaration](integrated-declaration.txt) as evidence about Mira. The first three claims are explicit. The last line of reasoning is different.

1. **Expertise.** `can-apply source-analysis` establishes the skill under [§4.1](README.md#skill-grammar).
2. **Access.** `has-access approval-recorder` states the means under [§5.1](README.md#tool-grammar). A service outage could still prevent execution.
3. **Authority.** The [§7.1 grant](README.md#authority-grammar) covers publication of article A revision 1 within editorial release.
4. **Readiness.** [§6.1](README.md#procedure-grammar) puts the source check first. No trace in the declaration shows that anyone performed it.

**Verdict · Unknown.** The desk cannot establish eligibility from this declaration alone. A timestamped check for this revision before the attempt would supply the missing evidence. Evidence that the check was skipped would instead make the attempt ineligible.

## Keep the cases separate

The editors’ names recur in independent examples. Never pool their permissions.

- **Draft review.** In the [draft review exercise](README.md#start-here) Mira checks claims. The assignment alone says nothing about approval.
- **Split desk.** In the [access comparison](consistency.md#what-changes-with-access) and [the authority example](#authority-example) Mira may approve but is explicitly denied recorder access. Jules has access and is explicitly denied approval.
- **Release desk.** In the [editorial example](#editorial-example) Mira performs release approval and has both rights and access. Jules proposes the article. Jules’s recorder access and decision rights remain unknown. See the separate [assignment variants](#assignment-variants).

## Test one change

At the **Release desk**, assume a separate trace shows that Mira already checked the source. Keep all other facts as declared. She now meets the four conditions for an attempt. Start each variation from this case.

- **Remove the explanation.** [8.1 Enabling reference](README.md#enabling-skill-grammar) is optional. [4.1 SkillUse](README.md#skill-grammar) and [5.1 Access](README.md#tool-grammar) still hold. Eligibility stays the same.
- **Remove access evidence.** Silence leaves access unknown. Replace the grant of access with an explicit denial instead and the attempt fails the policy. Source analysis cannot restore access.
- **Record first.** A later check cannot repair the reversed trace. Even a receipt leaves [6.1 Procedure](README.md#procedure-grammar) unsatisfied. The prior check was absent at the time of recording.
- **Change the performer.** Assign release approval to Jules under [3.1 Assignment](README.md#agent-grammar). The [2.1 outcome](README.md#role-grammar) and procedure survive. Jules already has the skill. Neither Mira’s access nor her grant transfers. The earlier source check remains evidenced. It says nothing about who may decide. Eligibility for Jules remains unknown.
- **Ask about revision 2.** Keep the same declarations. [7.1 Authority](README.md#authority-grammar) covers revision 1 alone. Without further evidence, revision 2 authority is unknown. The role and the trace still concern revision 1.

<a name="trace-evidence"></a>

## Would a receipt prove the order?

The Release desk declaration specifies the procedure. A separate hypothetical trace of
check-source followed by record-decision with the decision recorded satisfies
it. Reversing the steps fails even if the receipt exists. No actual execution
is claimed by the declaration or this hypothetical trace.

## Change the policy

At the **Release desk**, consider the row with explicit lack of expertise and all other facts affirmative. The desk rejects the attempt. A second team uses the same procedure but requires only access, scoped authority and the prior check. It permits the same attempt. Both teams still read the expertise denial the same way. Neither policy proves that the decision was recorded.

[Challenge the policy](#demonstration) with a different rule about who checks the source. For the full reasoning, inspect the [declaration and map](#editorial-example), the [sixteen combinations](#interaction-cases) under the first policy or the [differences between concepts](#pairwise-collision-review).

## Editorial example

**Release desk · Article A · Revision 1 · Editorial release**

Mira and Jules are human agents. The release-approval role owns the approval decision for article A revision 1 within editorial release. Mira performs it. Jules performs the article-proposal role, which owns the proposal for article A within editorial review.

Both agents can apply source analysis, the expertise of evaluating evidence supporting an article. Mira has access to the approval recorder. It records a supplied decision from a decision, revision and scope and returns a receipt.

Mira may approve publication of article A revision 1 within editorial release. The approval-review procedure checks the source then records the decision, with the decision recorded as its completion condition. The optional enabling reference explains how evidence evaluation informs the supplied decision. Jules's access and authority are unknown. No execution is asserted.

The declaration is in [integrated-declaration.txt](integrated-declaration.txt). Its terms and productions are defined in [the Specification](specification.md).

![Release desk · Integrated editorial relationships](diagrams/integrated.svg)

```text
Jules → performs → article-proposal → owns → article proposal
Jules → can apply → source-analysis
Mira → performs → release-approval → owns → approval decision
Mira → can apply → source-analysis
Mira → has access → approval-recorder
Mira → may decide → approve publication → article A revision 1 → editorial release
Mira → uses approval-recorder enabled by → source-analysis
approval-review → check-source → record-decision → decision recorded
```

The arrows identify distinct relationships. The procedure is defined independently of assignment. The example policy requires all four facts for compliant approval through this tool. This is a local policy.

<a name="interaction-cases"></a>

## Which combinations permit an attempt?

Use only the **Release desk** policy. Y and N are explicit facts. E is expertise, A is access, D is decision authority and R means the source check is evidenced before the attempted recording. R alone does not establish completion. Find the row that matches your four answers. Only the first permits an attempt. If any answer is No, the attempt fails even when other answers are unknown. With only Yes and Unknown answers, including at least one Unknown, eligibility remains unknown. Try a mixed case in the [exercise](#integrated-consistency-report).

| E | A | D | R | Eligibility | Missing conditions |
|---|---|---|---|---|---|
| Y | Y | Y | Y | eligible | none |
| Y | Y | Y | N | ineligible | readiness |
| Y | Y | N | Y | ineligible | authority |
| Y | Y | N | N | ineligible | authority, readiness |
| Y | N | Y | Y | ineligible | access |
| Y | N | Y | N | ineligible | access, readiness |
| Y | N | N | Y | ineligible | access, authority |
| Y | N | N | N | ineligible | access, authority, readiness |
| N | Y | Y | Y | ineligible | expertise |
| N | Y | Y | N | ineligible | expertise, readiness |
| N | Y | N | Y | ineligible | expertise, authority |
| N | Y | N | N | ineligible | expertise, authority, readiness |
| N | N | Y | Y | ineligible | expertise, access |
| N | N | Y | N | ineligible | expertise, access, readiness |
| N | N | N | Y | ineligible | expertise, access, authority |
| N | N | N | N | ineligible | expertise, access, authority, readiness |

Eligible means the policy permits the attempt. It does not prove execution. The closest rejected case explicitly rules out readiness alone. Omitting the enabling reference leaves Y/Y/Y/Y eligible. Replacing readiness with silence yields Y/Y/Y/unknown. The first three facts remain supported and eligibility is unestablished. An explicit no would establish ineligibility.

<a name="pairwise-collision-review"></a>

## Which facts can you substitute?

For each pair, try using the first fact to answer the other question or the reverse. Check the two named productions in [2.1 Role](README.md#role-grammar), [3.1 Agent](README.md#agent-grammar), [4.1 Skill](README.md#skill-grammar), [5.1 Tool](README.md#tool-grammar), [6.1 Procedure](README.md#procedure-grammar) and [7.1 Authority](README.md#authority-grammar). The [rules behind the reading](#concept-checks) give the supporting derivations.

| Pair | Distinguishing question | Substitution and verdict |
|---|---|---|
| Role / Agent | What owns the outcome and who performs it? | An agent ID cannot replace the owned outcome and boundary. |
| Role / Skill | Who owns the result and what expertise is reusable? | A skill cannot own the result. |
| Role / Tool | Who owns the outcome and what operation runs? | A tool operation cannot declare responsibility. |
| Role / Procedure | What is owned and what steps apply? | A step sequence cannot assign ownership. |
| Role / Authority | What outcome is owned and what decision is permitted? | Ownership cannot replace a scoped decision grant. |
| Agent / Skill | Who acts and what expertise is available? | A skill ID cannot identify the performer. |
| Agent / Tool | Who acts and what operation is exposed? | A tool ID cannot resolve an agent reference. |
| Agent / Procedure | Who performs and what sequence applies? | A sequence cannot identify a performer. A procedure can exist without an agent. |
| Agent / Authority | Who is present and who may decide? | An agent declaration supplies no grant. |
| Skill / Tool | What expertise and what operation? | A skill ID cannot resolve a tool reference. |
| Skill / Procedure | What craft and what mandatory sequence? | Expertise cannot supply a missing step. |
| Skill / Authority | What can the agent do well and what may they decide? | Expertise cannot supply permission. |
| Tool / Procedure | What operation and what ordered routine? | A tool cannot replace the required ordering. |
| Tool / Authority | What can be executed and what may be decided? | Access cannot authorize approval. |
| Procedure / Authority | What steps and what permission? | A completed sequence cannot grant a decision. |

<a name="representation-and-variation-checks"></a>

## What changes the meaning?

| Change | Consequence | Rule |
|---|---|---|
| Replace Mira with Jules as performer | Role and procedure unchanged. Jules retains declared expertise. Access and authority remain unknown until separately declared. | Assignment resolves agent and role only. |
| Reverse the arrow from Mira to release approval | The reversed arrow makes a role perform an agent. | Agent performs role. |
| Change only EnablingReference SkillRef to ToolRef. Keep source-analysis as the input reference. | The name fails ToolRef resolution. | source-analysis names a skill only, not a tool. |
| Keep the original production. Replace source-analysis with missing-skill. | The name fails SkillRef resolution. | missing-skill has no skill declaration. |
| Mark the all-yes example ineligible | The label contradicts the desk’s rule. | All four conditions hold. |
| Rename Mira and identifiers consistently | Same conclusions. | References preserve identity. |
| Reorder independent declarations | Same conclusions. | Reference resolution uses the declaration set. |
| Reverse check-source and record-decision | Procedure fails. | Required steps occur in order. |
| Successful recording by an explicitly unauthorized agent | Recording alone establishes no approval authority. | Access and authority are independent. |

<a name="round-trip-and-transfer"></a>

## Does the reasoning transfer?

Start again from the [Release desk declaration](integrated-declaration.txt). Reconstruct the scenario from that declaration alone. Check role ownership, performer, expertise, tool access, procedure and scoped authority. The declaration leaves execution and Jules’s access and approval authority unknown. Compare your reconstruction with the [nine relationships](model.md#relationship-map).

### A second domain

For build 42 in staging, the release steward owns the release decision. Jo performs the role. Jo and Kit know signature verification. Kit has access to a register that records a build decision and returns a receipt. Jo explicitly lacks register access.

The procedure requires checking the signature before recording. Completion requires a receipt. Only the signature check is evidenced, with no known checker. Jo may approve build 42 in staging. Kit is expressly denied that decision.

**Predict the effect of replacing Jo with Kit as steward.** Which declarations would have to change to let Kit approve, and what would prove completion?

The [assignment](README.md#agent-grammar) changes. The duty and procedure survive. Both agents retain their expertise. Kit still has access and a denial. Jo retains approval authority and lacks access. Replacing Kit’s denial with a matching grant would establish permission. Simply adding the grant would create a conflict. To establish completion, show a recording after the signature check and its receipt. The checker’s identity remains unknown.

<a name="concept-checks"></a>

## Which rules support the reading?

Read the declaration with the productions in the [Specification](specification.md). Each row gives the
production, the supported fact and the closest challenge. Use the last column to find where a superficially similar claim fails.

| Concept | Derivation and supported fact | Challenge and verdict |
|---|---|---|
| Role | Role → role RoleId owns Outcome within Boundary. release-approval owns the scoped decision. | A bare role ID fails at owns. A tool as outcome is readable but does not name a result. |
| Agent | Agent → agent AgentId kind AgentKind named DisplayName; Assignment resolves agent and role. Mira performs release-approval. | A missing role is readable and fails resolution. No authority follows from assignment. |
| Skill | Skill → skill SkillId means Expertise; SkillUse resolves agent and SkillRef. Both agents can apply source-analysis. | A report in SkillRef fails resolution. SkillDenial contradicts the corresponding positive claim. |
| Tool | Tool → tool ToolId operation Operation input Input result Result; Access resolves agent and ToolRef. Mira has access. | SkillRef in the tool position fails resolution. A service outage prevents execution without revoking access. |
| Procedure | Procedure → procedure ProcedureId steps StepId then StepId complete-when Completion. Check precedes recording. | Reversed trace fails order; failed save fails completion even with correct order. |
| Authority | Authority → agent AgentId may-decide Decision on Subject within Scope. Mira may approve the stated revision in editorial release. | Missing scope fails at within. A grant for another revision does not establish this permission. |

The enabling reference derives from EnablingReference with a ToolRef and a
SkillRef. Omitting it leaves the independent declarations intact. None of the
declarations establishes actual execution. An explicit denial conflicts with
a grant for the same decision, subject and scope. No declaration order resolves
that conflict.

<a name="demonstration"></a>

## Where would you draw the line?

Return to the [Release desk exercise](#integrated-consistency-report). Compare four Yes answers with the same case after changing only the prior check to No. Eligibility changes while the other facts remain fixed. The unauthorized recording case shows why a receipt cannot establish approval authority.

Suppose the grant itself reads “only after checking the source.” Would you treat that phrase as a limit on authority or as a step in the procedure? Here the grant names the revision and release, and the desk separately requires a check. The grammar provides no general rule for evaluating conditions embedded in free text.

To dispute the model, try changing a single rule in [the approval diagnostics](#approval-diagnostics). Name the declaration that would produce a different verdict, then ask whether it changes the meaning of a fact or the desk’s policy. A useful objection to the Release desk is that it accepts a prior check without identifying the checker. A desk requiring the approver’s own check would need more evidence. Which policy does your reading assume?

[Find or open a project issue](https://github.com/agentic-sxp/agentic-sxp/issues). For example, link to [§6.1](README.md#procedure-grammar), give two histories in which different people checked the same source, and explain which one your desk would accept. Would you change the procedure language or keep that condition in a local policy?

<a name="a-painting-goes-on-loan"></a>

## Document review and loan approval

**Policy.** The file review covers missing documents. Only the curator may approve the spring loan. Approval and dispatch are separate decisions.

**Input and result.** A price quote fails the insurance requirement. A recorded finding lists the certificate as missing. After a valid certificate is supplied, a repeated check produces an empty list. The check is complete when the comparison and recording requirements are met. An empty form alone proves neither. A completed check remains valid if the curator declines the loan.

<a name="the-handover-test"></a>

### Reassignment

```text
role file-check owns "report missing documents" within "museum loans"
agent finch kind software named "Finch"
agent finch performs file-check
```

Replacing the original performer with the software agent changes the assignment. The procedure, role and decision rights remain fixed. A duplicate role identifier prevents unique resolution. An archive outage affects execution without invalidating the assignment. Accepting a quote as proof of insurance produces an incorrect result even when retrieval succeeds.

<a name="what-changes-with-access"></a>

## Split desk access and authority

Article A, revision 1, editorial release. Both editors have equal expertise. The [authority declarations](#authority-example) specify separate rights.

| Editor | Recorder access | Approval |
| --- | --- | --- |
| Mira | Explicitly denied | Granted |
| Jules | Granted | Explicitly denied |

A receipt confirms recording. It cannot establish approval authority. Granting Mira access changes only access. Removing the denial for Jules without granting approval makes permission unknown. A grant for revision 1 leaves revision 2 undecided.

Under a different policy, recording may itself constitute approval. Restricting the recorder to authorized approvers can make the two rights coincide. Delegated entry of a prior decision would break that correspondence unless the policy excludes it.

In a separate draft review, Mira checks sources using fact-checking expertise and a source search tool, then records unsupported claims. The work establishes no approval right.

<a name="challenge-a-clause"></a>

## Subject identity and scope

Two alternative grants for the same curator and loan illustrate the [authority rule](README.md#authority-grammar).

```text
agent kim kind human named "Kim"
agent kim may-decide "approve" on "loan 42" within "spring exhibition"
```

For an autumn exhibition, the spring grant no longer matches. Permission is unknown without further declarations.

```text
agent kim kind human named "Kim"
agent kim may-decide "approve" on "loan 42" within "permanent collection"
```

The second grant applies across seasons if the collection and loan identity remain fixed. A change of dates may create a new loan under local policy even when the number stays the same. Explicit revision identifiers can distinguish those subjects at the cost of renewing grants after minor edits.

## Relationship baseline

Independent case using the [nine model relationships](model.md#relationship-map). The release policy applies procedure P to role R. Agents A and B are declared. B has no initial assignment, capability, access or grant on record.

1. A performs R.
2. R owns the publication decision for revision 1 of document D within editorial release.
3. A can apply skill S, source analysis.
4. Tool T records a supplied decision, revision and scope and returns a receipt.
5. A has access to T.
6. A’s use of T refers to S because source analysis informs the supplied decision.
7. P requires a source check followed by recording the decision.
8. P requires a recorded decision for completion.
9. A may approve publication of D, revision 1, within editorial release.

Each variation below starts from this baseline. The numbers also identify the rows in the [text equivalent](model.md#relationships-in-words).

### Assignment variants

[Baseline](#relationship-baseline) · R is initially assigned to A.

- Replace A with B in row 1. B owes the outcome in row 2. P still applies under the release policy. Rows 3, 5 and 9 still concern A. B’s expertise, access and approval right remain unknown.
- Remove row 1. R is vacant. The responsibility, procedure and A’s separate capabilities and rights remain defined.
- Assign B an additional approval duty. B still needs a matching approval grant. Renaming a duty cannot extend a grant.

### Access variants

[Baseline](#relationship-baseline) · A has skill S and access to tool T.

- Remove row 6. The explanation disappears. Every other fact remains.
- Retain row 6 and replace row 5 with an explicit denial. A lacks access to T. The reference cannot restore it.
- Replace S in row 6 with undeclared skill X. The reference fails resolution. Substituting P fails the type check.
- Replace row 6 with a claim that S grants A access to T. The grammar rejects this reversed grant. Access connects an agent to a tool.
- Deny A the capability in row 3. Row 5 still permits access. The explanation in row 6 cannot establish expertise.

### Procedure variants

[Baseline](#relationship-baseline) · Local policy requires procedure P for role R.

- Remove only the local policy connecting P to R. Both declarations remain valid. Assignment to R no longer establishes that P applies.
- Record the decision before checking the source. The receipt supports row 8 but the sequence violates row 7. P is incomplete.

### Authority variants

[Baseline](#relationship-baseline) · A may approve revision 1 of D within editorial release.

- Omit row 9. A’s right to approve is unknown. Replace it with a denial instead and the right is denied. Retain both the grant and denial and the conflict remains unresolved in either order.
- Change the requested revision to 2. The grant for revision 1 leaves approval of revision 2 unknown.
- After reassignment to B, grant B approval for D, revision 1, within editorial release. With no conflicting denial the grant settles authority. Under the [four conditions for an attempt](#integrated-consistency-report), B still needs expertise, access and evidence of the required prior check. A receipt alone supplies no grant.

## Declaration reference

Each group applies one [specification clause](specification.md). Groups are independent. Shared identifiers refer to the definitions linked within each group. A replacement describes an alternative declaration set. Only an explicit addition combines statements.

### Identifier syntax

Under the [identifier production](README.md#role-grammar), `review-2` is valid. The first character of `2-review` fails Letter. In `agent finch performs file-check`, the literals are `agent` and `performs`. The two identifiers resolve against the [loan declarations](#the-handover-test).

<a name="role-example"></a>

## Role declarations

[Formal rule](README.md#role-grammar)

Agent identifiers use the [agent definitions](#agent-example).

```text
role editorial-review owns "identification of unsupported claims" within "draft review"
agent mira performs editorial-review
```

![Mira and then Jules perform the same editorial review role, which owns identification of unsupported claims](diagrams/relationship-1.svg)

```text
Before: mira (Mira) → performs → editorial-review → owns → identification of unsupported claims
After:  jules (Jules) → performs → editorial-review → owns → identification of unsupported claims
```

Replacement assignment for the unchanged role

```text
agent jules performs editorial-review
```

Replacing Mira with Jules leaves the role and outcome unchanged. Neither assignment establishes final publication approval. A name, a tool or a report alone cannot specify the outcome and boundary owned by a role.

```text
role editorial-review owns "publication approval" within "release"
role editorial-review owns "identification of unsupported claims" within "draft review"
```
This pair conflicts. The same identifier cannot silently refer to both duties.

### Role errors

- `role Mira` lacks the owned outcome and boundary. A name alone cannot declare a role.
- `role editor owns "spreadsheet" within "review"` names a tool rather than an outcome. State what result is owned.
- `role editor owns "review-report" within "review"` names a finished artifact without specifying the outcome it represents.
- `agent mira performs missing-role` is readable but invalid when no such role is declared.
- `role editor owns "claim review" within "draft"` followed by `agent mira performs editor` does not establish permission to approve publication. An explicit denial of that permission contradicts the permission claim. Without evidence, permission remains unknown.

A different outcome such as identifying outdated claims changes the obligation even if the performer stays the same. No enabler reference is required for a role declaration.

<a name="procedure-example"></a>

## Procedure declarations

[Formal rule](README.md#procedure-grammar)

```text
procedure source-review steps check-source then record-finding complete-when "finding recorded"
```

![Source review checks the source, records the finding and completes when the finding is recorded](diagrams/relationship-2.svg)

```text
Procedure source-review
  check-source → record-finding → finding recorded
```

A source check followed by a confirmed save of the finding satisfies the procedure. The performer does not affect the required sequence.

### Procedure errors

- `record-finding → check-source` produces the same report but violates the required order.
- `record-finding` omits the required source check, even if the finding is recorded.
- `check-source → record-finding` follows the order, but the save fails and no finding is recorded. The completion condition is false, so the trace does not satisfy the procedure.
- With no performer or trace, the procedure remains defined. Its performance is unknown.
- `procedure source-review steps source-analysis complete-when "finding recorded"` names expertise as a step and leaves out the required sequence. It is readable but does not satisfy the declared procedure.
- Requiring both check-source before record-finding and record-finding before check-source makes the ordering impossible. Resolve the conflicting requirements before relying on the procedure.

A procedure declaration does not assign responsibility, identify a performer or establish expertise, tool access, procedural readiness or decision authority. Evidence for each must be supplied separately. An explicit denial contradicts the corresponding claim. Missing evidence leaves it unknown.

<a name="agent-example"></a>

## Agent declarations

[Formal rule](README.md#agent-grammar)

```text
agent mira kind human named "Mira"
agent jules kind software named "Jules"
agent mira performs editorial-review
```

Using the [role declaration](#role-example), Mira performs editorial-review, which owns identification of unsupported claims. Replacing the assignment with `agent jules performs editorial-review` makes Jules the performer of the same responsibility.

![Mira and Jules each perform the editorial review role with the same responsibility](diagrams/relationship-3.svg)

```text
mira (Mira)   → performs → editorial-review → owns → identification of unsupported claims
jules (Jules) → performs → editorial-review → owns → identification of unsupported claims
```

These diagrams show separate assignments. If Mira instead performs a role that identifies outdated claims, the responsibility changes and Mira's identity stays fixed. No publication approval follows from either assignment.

### Agent errors

- Two agents named "Mira" can have IDs `mira-human` and `mira-system`. Use the intended ID. A display name alone cannot select one.
- `agent mira performs missing-role` is readable but fails role resolution when that role is absent.
- `agent mira performs spreadsheet` fails the role type rule when spreadsheet names only a tool.
- With agent and role declarations but no assignment, both remain defined. Similar names do not establish who performs the role.
- `agent mira performs` lacks the required RoleRef. The assignment production cannot read it.

<a name="skill-example"></a>

## Skill declarations

[Formal rule](README.md#skill-grammar)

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

Input “The wording looks good” leaves approval scope unresolved. Lookup retrieves the statement. The facilitator identifies ambiguity and requests clarification. The recorder retains pending status. Confirmation of wording alone supports only that limited decision. “The example is correct” likewise leaves acceptance of the full deliverable unknown.

![Facilitator and recorder both apply ambiguity detection, with clarification and recording as separate outcomes](diagrams/relationship-4.svg)

```text
facilitator → can apply → ambiguity-detection
recorder    → can apply → ambiguity-detection
facilitator → asks for clarification
recorder    → records the limited decision
```

The arrows to the skill show expertise. The separate outcomes follow from the team's role responsibilities. Neither agent gains acceptance authority. Removing the recorder's skill declaration leaves its expertise unknown and leaves both roles and the facilitator's expertise intact.

### Skill errors

- `agent facilitator can-apply review-report` fails reference resolution if review-report names only a report. A checklist or lookup operation likewise establishes no transferable expertise by itself.
- `agent recorder cannot-apply ambiguity-detection` explicitly contradicts a claim that the recorder can apply it. Silence leaves that claim unknown.
- An agent declared able to detect ambiguity but explicitly denied approval authority can identify an unclear decision. Claiming approval rights from the skill alone violates the separation of expertise and authority.
- A training package may describe ambiguity detection. Possessing the package alone does not establish that its holder can apply the skill.

<a name="tool-example"></a>

## Tool declarations

[Formal rule](README.md#tool-grammar)

Agent identifiers use the [agent definitions](#agent-example).

```text
tool lookup operation "lookup editorial status" input "article ID" result "status"
agent mira has-access lookup
agent jules has-no-access lookup
```

Fixed input A17, expected result “in review” on successful execution. Both agents have equal expertise. Replacing the access declarations changes only the permitted user.

![Lookup access moves from Mira to Jules while the other agent has no access](diagrams/relationship-5.svg)

```text
Before: mira  → has-access    → lookup
        jules → has-no-access → lookup
After:  jules → has-access    → lookup
        mira  → has-no-access → lookup
```

Replacement access declarations

```text
agent jules has-access lookup
agent mira has-no-access lookup
```

Access predicts who may attempt the lookup through this exposure. If the service is down, the access declaration still holds and a successful result cannot be claimed. Neither access nor a successful lookup assigns responsibility or decision authority. A real result requires evidence of execution.

### Tool errors

- Removing both access declarations leaves both agents' access unknown. Listing the tool grants neither access.
- `agent mira has-access missing` fails reference resolution when missing is undeclared.
- `agent mira has-access ambiguity-detection` fails when that ID names only a skill. Matching display names cannot resolve a tool reference.
- `skill ambiguity-detection has-tool lookup` cannot be read as a Tool or Access declaration. Skills do not own tools.
- `skill ambiguity-detection grants-access jules lookup` fails the Skill production at grants-access. Access is declared for the receiving agent directly.
- A service outage contradicts a claim of successful execution for an attempted lookup during that outage. It does not revoke declared access.

<a name="authority-example"></a>

## Authority declarations

[Formal rule](README.md#authority-grammar)

**Split desk · Article A · Revision 1 · Editorial release**

Both agents have equal editing expertise. The recorder accepts a supplied decision and returns a receipt.

```text
tool approval-recorder operation "record supplied decision" input "decision, article revision, release scope" result "receipt identifying recorded decision"
```

Agent identifiers use the [agent definitions](#agent-example).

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

### Authority errors

- Permission for revision 1 cannot authorize revision 2 after substitution. A new grant is needed for revision 2.
- “The wording looks good” concerns wording. It does not establish approval of publication.
- Adding a denial for Mira's identical decision, subject and scope creates a conflict. Reversing the declarations leaves the conflict unchanged. If a stated policy resolves it, identify that policy and apply it in either order. Otherwise ask the policy owner to decide.
- `agent mira may-decide "approve publication" on "article A revision 1"` lacks the required scope and fails the Authority production.
- A grant to approve wording cannot establish a grant to approve publication. A recorder exposing the recording operation cannot supply the missing grant.
- With no grant or denial for a decision, permission is unknown. An explicit denial contradicts it.

Renaming the agents or applying the same scoped decision to a museum exhibition leaves the access and authority distinction unchanged. Changing only access changes the means of recording, while changing only authority changes the right to decide.

<a name="enabling-skill-example"></a>

## Enabling skill declarations

[Formal rule](README.md#enabling-skill-grammar)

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

### Enabling skill errors

- Omit the last declaration. The description remains valid and the stated expertise and access remain unchanged.
- Replace `ambiguity-detection` in the reference with `missing-skill`. The text is readable but the skill reference fails resolution. A procedure ID in that position also fails the skill type rule.
- Keep the reference and replace `has-access` with `has-no-access`. The reference resolves, but access is explicitly denied. Claiming the reference grants access is invalid.
- Keep access and replace `can-apply` with `cannot-apply`. The agent has access and is explicitly denied the skill. Access cannot establish expertise.
- Give Jules the same skill. This establishes no tool access or decision authority for Jules. `skill ambiguity-detection has-tool lookup` fails the Skill production at `has-tool`. `skill ambiguity-detection grants-access mira lookup` also fails at `grants-access`.
- Replace lookup with a second declared implementation of the same operation. The skill can be reused. Access to the second tool must be checked separately.

### Three verdicts
Omission is valid. A nonexistent skill fails resolution. The unsupported grant `skill ambiguity-detection grants-access mira lookup` fails syntax. In all three cases, the independent access declaration determines what is known about access.

## Loan scope

<a name="museum"></a>

### Seasonal applicability

The [file review](#the-handover-test) uses the following independent statements about expertise, access, procedure and approval.

```text
skill insurance-check means "tell a certificate of cover from a quote"
agent finch can-apply insurance-check
tool archive operation "retrieve attachments" input "request number" result "attached files"
agent finch has-access archive
agent finch uses archive enabled-by insurance-check because "recognizing a quote helps Finch choose the certificate among the attachments"
procedure check-loan steps compare then record-gaps complete-when "result saved in the loan file"
agent kim kind human named "Kim"
agent kim may-decide "approve" on "loan of The Crossing" within "spring exhibition"
agent finch may-not-decide "approve" on "loan of The Crossing" within "spring exhibition"
```

Recording before comparison violates the sequence. A successful retrieval cannot show whether the result was checked. The enabling reference explains document selection without granting access. Removing the denial leaves Finch’s approval right unknown from these statements alone.

| Subject | Spring | Autumn |
| --- | --- | --- |
| File review | Finch | Finch |
| Kim’s approval right | Granted | Unknown |
| Finch’s approval right | Denied | Unknown |

The duty applies to all museum loans. Both decision statements apply only to spring. Neither grants shipping rights. [Loan 42](#challenge-a-clause) is a separate subject.

## Access diagnostics

The [enabling declaration](#enabling-skill-example) supplies all references. Each replacement affects only the access statement.

- `agent mira has-access lookup` fits [Access](README.md#tool-grammar) and resolves both identifiers. Mira has declared access. Runtime availability and approval remain unknown.
- `agent mira has-access` fails Access at the required ToolRef.
- `agent mira has-access missing` fits Access but no tool named missing exists.
- `agent mira has-access ambiguity-detection` fits Access but names a skill where a tool is required.
- `skill ambiguity-detection has-tool lookup` and `skill ambiguity-detection grants-access mira lookup` each fail [Skill](README.md#skill-grammar) where it requires `means`. Neither can match Access, which starts with `agent`.

In the failed trials the replacement supplies no usable access evidence. The retained explanation cannot repair the declaration. Omit the line altogether and access is unknown. Replace it with `agent mira has-no-access lookup` and access is denied even though the explanation remains.

## Approval diagnostics

Each change applies independently to the [Split desk declarations](#authority-example). The recorder and both agent definitions remain fixed.

| Change | First check that matters | What survives |
| --- | --- | --- |
| Delete the scope from Mira’s grant | Authority requires `within` and Scope after Subject. The sentence is incomplete. | Her lack of recorder access is still explicit. |
| Replace Mira’s identifier with undeclared `mina` | Syntax fits, but AgentId has no target. | The line grants Mira nothing. Jules still has access. |
| Use `approval-recorder` as AgentId | That name identifies a tool only. AgentId needs an agent. | The operation remains defined. |
| Omit Mira’s grant | No declaration establishes the right or its denial. | The permission is unknown. |
| Replace `may-decide` with `may-not-decide` | AuthorityDenial names the same decision, subject and scope. | The permission is denied. |
| Add that denial alongside the original grant | Two applicable declarations conflict in either order. | Neither overrides the other by position. |
| Ask about revision 2 instead | The subject differs from the grant. | Revision 1 remains covered. Revision 2 is unknown. |

A receipt for Jules establishes successful recording. The explicit denial still applies. Recording supplies no evidence of permission to decide.
