# Specification

Finch checks museum loan files. Can it approve the loan of *The Crossing*? The ASXP specification lets you test a claim like this against the exact words of an agreement.

<figure class="handover">
<figcaption>The museum · Two different claims</figcaption>
<div><strong>Finch</strong> performs the file check → owes a report</div>
<div><strong>Kim</strong> may approve the spring loan → holds a right</div>
<p>Changing who owes the report leaves the grant untouched.</p>
</figure>

Read the [assignment](README.md#agent) beside the [curator’s grant](README.md#authority). Then [move the exhibition to autumn](interpretation.md#museum). Which conclusions survive? [Test the driver’s request](consistency.md#museum-loan) against the same declarations.

Each clause starts with a concrete case. The **grammar** tells you how to write each statement. The **counterexamples** show where a statement or an inference breaks. If the symbols are unfamiliar, [read one rule word by word](conventions.md#conventions).

## Follow the receipt

At the **Split desk**, a receipt names an editor. Can that editor approve the release? Trace the claim through the rules, or use the directory to check a different declaration.

1. **Identify the agent.** Resolve the recorder’s entry by [agent identifier](README.md#agent-grammar). Two editors can share a display name.
2. **Check the operation.** The [recorder](README.md#authority) takes a supplied decision. A receipt proves recording. The [access rule](README.md#tool-grammar) tells you what an agent may attempt.
3. **Locate the grant.** Compare the Split desk declarations for [Mira and Jules](README.md#authority-example). Match the agent, decision, subject and scope. No matching evidence leaves the answer [unknown](interpretation.md#scope).

## Clause directory

| Clause | Question | Inspect |
| --- | --- | --- |
| [1 Conventions](conventions.md#conventions) | How do names resolve? | [Names and references](conventions.md#names) |
| [2 Role](README.md#role) | What responsibility survives a handover? | [Role grammar](README.md#role-grammar) |
| [3 Agent](README.md#agent) | Who performs the role? | [Assignment](README.md#agent-grammar) |
| [4 Skill](README.md#skill) | What expertise can the agent apply? | [Skill use and denial](README.md#skill-grammar) |
| [5 Tool](README.md#tool) | What operation is available to whom? | [Access and denial](README.md#tool-grammar) |
| [6 Procedure](README.md#procedure) | What must happen before completion? | [Ordered steps](README.md#procedure-grammar) |
| [7 Authority](README.md#authority) | Who may make this decision? | [Scoped grant](README.md#authority-grammar) |
| [8 Enabling skill](README.md#enabling-skill) | How does expertise help with this operation? | [Optional reference](README.md#enabling-skill-grammar) |
| [9 Interpretation](interpretation.md#interpretation) | Where does a claim fail? | [Diagnosis](interpretation.md#diagnosis) |

The [conceptual model](model.md) explains why these facts vary independently. The [editorial example](consistency.md#editorial-example) combines them under a particular policy.
