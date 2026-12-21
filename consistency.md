# Worked examples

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

- **Draft review.** In the [overview](README.md#the-protocol-in-one-view) Mira checks claims. The assignment alone says nothing about approval.
- **Split desk.** In the [Proposal](proposal.md#what-changes-with-access) and [§7.2](README.md#authority-example) Mira may approve but is explicitly denied recorder access. Jules has access and is explicitly denied approval.
- **Release desk.** In the [model](model.md#a-release-review) and the [editorial example](#editorial-example) Mira performs release approval and has both rights and access. Jules proposes the article. Jules’s recorder access and decision rights remain unknown. The handover to Lee is a separate variation.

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

The [sixteen combinations](#interaction-cases) below use the first team’s policy throughout.

## Editorial example

**Release desk · Article A · Revision 1 · Editorial release**

Mira and Jules are human agents. The release-approval role owns the approval decision for article A revision 1 within editorial release. Mira performs it. Jules performs the article-proposal role, which owns the proposal for article A within editorial review.

Both agents can apply source analysis, the expertise of evaluating evidence supporting an article. Mira has access to the approval recorder. It records a supplied decision from a decision, revision and scope and returns a receipt.

Mira may approve publication of article A revision 1 within editorial release. The approval-review procedure checks the source then records the decision, with the decision recorded as its completion condition. The optional enabling reference explains how evidence evaluation informs the supplied decision. Jules's access and authority are unknown. No execution is asserted.

The declaration is in [integrated-declaration.txt](integrated-declaration.txt). Its terms and productions are defined in [the protocol](README.md).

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

Use only the **Release desk** policy. Y and N are explicit facts. E is expertise, A is access, D is decision authority and R means the source check is evidenced before the attempted recording. R alone does not establish completion. Find the row that matches your four answers. Only the first permits an attempt. If any fact is unknown, return to the [exercise](#integrated-consistency-report) instead.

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

Start again from the [Release desk declaration](integrated-declaration.txt). Reconstruct the scenario from that declaration alone. Check role ownership, performer, expertise, tool access, procedure and scoped authority. The declaration leaves execution and Jules’s access and approval authority unknown. Compare your reconstruction with the [nine relationships](model.md#a-release-review).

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
