# Worked examples

Can Mira record a publication approval for article A, revision 1? Start by choosing the case. The same names appear in several independent examples. Never pool their permissions.

- In the [overview](README.md#the-protocol-in-one-view) Mira checks claims. The editorial review assignment gives her no approval rights by itself.
- In the [Proposal](proposal.md#what-changes-with-access) and [Authority example](authority.html#authority-example) Mira may approve but lacks recorder access. Jules has access and is explicitly denied approval.
- In the [model](model.md#a-release-review) and the release review below Mira performs release approval and has both rights and access. Jules proposes the article. The declaration leaves Jules’s recorder access and decision rights unknown.

## Integrated consistency report

The editorial team requires expertise, recorder access, a grant covering the revision and evidence of the prior source check before anyone may attempt approval through the recorder. **This is the team’s policy.** ASXP lets a reader describe each fact independently. The [declaration](integrated-declaration.txt) provides three of the four for Mira. It specifies the check but gives no trace that it happened. Eligibility is therefore unknown.

## Test one change

Assume a separate trace shows that Mira already checked the source. Keep all other facts as declared. She now meets the four conditions for an attempt. Start each variation from this case.

- **Remove the explanation.** [8.1 Enabling reference](enabling-skill.html#enabling-skill-grammar) is optional. [4.1 SkillUse](skill.html#skill-grammar) and [5.1 Access](tool.html#tool-grammar) still hold. Eligibility stays the same.
- **Remove access evidence.** Silence leaves access unknown. Replace the grant of access with an explicit denial instead and the attempt fails the policy. Source analysis cannot restore access.
- **Record first.** A later check cannot repair the reversed trace. Even a receipt leaves [6.1 Procedure](procedure.html#procedure-grammar) unsatisfied. The prior check was absent at the time of recording.
- **Change the performer.** Assign release approval to Jules under [3.1 Assignment](agent.html#agent-grammar). The [2.1 outcome](role.html#role-grammar) and procedure survive. Jules already has the skill. Neither Mira’s access nor her grant transfers. The earlier source check remains evidenced. It says nothing about who may decide. Eligibility for Jules remains unknown.
- **Ask about revision 2.** Keep the same declarations. [7.1 Authority](authority.html#authority-grammar) covers revision 1 alone. Without further evidence, revision 2 authority is unknown. The role and the trace still concern revision 1.

## Change the policy

Consider the row with explicit lack of expertise and all other facts affirmative. The team rejects the attempt. A second team uses the same procedure but requires only access, scoped authority and the prior check. It permits the same attempt. Both teams still read the expertise denial the same way. Neither policy proves that the decision was recorded.

The [interaction cases](#interaction-cases) below use the first team’s policy throughout.

## Editorial example

Mira and Jules are human agents. The release-approval role owns the approval decision for article A revision 1 within editorial release. Mira performs it. Jules performs the article-proposal role, which owns the proposal for article A within editorial review. Both agents can apply source analysis, the expertise of evaluating evidence supporting an article. Mira has access to the approval recorder. It records a supplied decision from a decision, revision and scope and returns a receipt. Mira may approve publication of article A revision 1 within editorial release. The approval-review procedure checks the source then records the decision, with the decision recorded as its completion condition. The optional enabling reference explains how evidence evaluation informs the supplied decision. Jules's access and authority are unknown. No execution is asserted.

The declaration is in [integrated-declaration.txt](integrated-declaration.txt). Its terms and productions are defined in [the protocol](README.md).

![Integrated editorial relationships](diagrams/integrated.svg)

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

## Interaction cases

Y and N are explicit facts. E is expertise, A is access, D is decision authority and R means the source check is evidenced before the attempted recording. R alone does not establish completion. Each row preserves all four answers. Expected and observed policy results agree by the four-condition policy above.

| E | A | D | R | Expected and observed | Missing conditions |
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

## Pairwise collision review

For each pair, try using the first fact to answer the other question or the reverse. Check the two named productions in [2.1 Role](role.html#role-grammar), [3.1 Agent](agent.html#agent-grammar), [4.1 Skill](skill.html#skill-grammar), [5.1 Tool](tool.html#tool-grammar), [6.1 Procedure](procedure.html#procedure-grammar) and [7.1 Authority](authority.html#authority-grammar). The [concept checks](#concept-checks) give the supporting derivations.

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

## Representation and variation checks

| Input | Expected and observed | Rule |
|---|---|---|
| Replace Mira with Jules as performer | Role and procedure unchanged. Jules retains declared expertise. Access and authority remain unknown until separately declared. | Assignment resolves agent and role only. |
| Reverse performer arrow in an isolated diagram | Reject at performs edge. | Agent performs role. |
| Change only EnablingReference SkillRef to ToolRef. Keep source-analysis as the input reference. | Reject at ToolRef resolution. | source-analysis names a skill only, not a tool. |
| Keep the original production. Replace source-analysis with missing-skill. | Reject at SkillRef resolution. | missing-skill has no skill declaration. |
| Mark the all-yes example ineligible | Reject at policy verdict. | All four conditions hold. |
| Rename Mira and identifiers consistently | Same conclusions. | References preserve identity. |
| Reorder independent declarations | Same conclusions. | Reference resolution uses the declaration set. |
| Reverse check-source and record-decision | Procedure fails. | Required steps occur in order. |
| Successful recording by an explicitly unauthorized agent | Recording alone establishes no approval authority. | Access and authority are independent. |

## Round trip and transfer

The prose yields the declaration linked above. Reconstruct the scenario from that declaration alone. Check role ownership, performer, expertise, tool access, procedure and scoped authority. The declaration leaves execution and Jules’s access and approval authority unknown. The independent reader’s observations are recorded separately on the Portfolio task.

Transfer input: build 42 staging has a release steward who owns the release decision. Jo performs the role. Jo and Kit know signature verification. Kit can access the register operation, which records a build decision and returns a receipt. Jo explicitly lacks register access. The procedure checks the signature then records the decision, with receipt required for completion. Only the signature check is evidenced, with no known checker. Jo may approve build 42 staging and Kit is explicitly denied that decision. Ask who owns, performs, knows, can execute and may approve, which steps apply and what remains unknown. The independent reader’s answers and any coaching belong in the task record.

## Demonstration

Open this report and the declaration. Compare the all-yes row with the row where readiness alone is no. Eligibility changes while the other facts remain fixed. The unauthorized recording case shows why a receipt cannot establish approval authority.

## Trace evidence

The declaration specifies the procedure. A separate hypothetical trace of
check-source followed by record-decision with the decision recorded satisfies
it. Reversing the steps fails even if the receipt exists. No actual execution
is claimed by the declaration or this hypothetical trace.

## Concept checks

Read the declaration with the productions in the [Specification](specification.md). Each row gives the
production, the supported fact and the closest challenge. The expected result
is the observed reading in each case.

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
