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

Keep the original spring terms instead. [Move the exhibition to autumn](interpretation.md#museum). Both the permission and the exclusion lose their match. Should a postponement really give us two unknowns? [Compare a grant that follows the collection](consistency.md#challenge-a-clause) and try to name a case where that would give away too much.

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
- **Split desk.** In the [access comparison](consistency.md#what-changes-with-access) and [§7.2](README.md#authority-example) Mira may approve but is explicitly denied recorder access. Jules has access and is explicitly denied approval.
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

To dispute the model, try changing a single rule in [§9.3](interpretation.md#audit). Name the declaration that would produce a different verdict, then ask whether it changes the meaning of a fact or the desk’s policy. A useful objection to the Release desk is that it accepts a prior check without identifying the checker. A desk requiring the approver’s own check would need more evidence. Which policy does your reading assume?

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

Article A, revision 1, editorial release. Both editors have equal expertise. The [authority declarations](README.md#authority-example) specify separate rights.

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
