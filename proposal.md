# Proposal

Two editors know the same craft. One can record a decision. The other may make it. If an entry says only “publication editor”, what can a reader safely conclude?

ASXP proposes that a description of an agent system should let a reader check each of these facts independently. The reason is simple. A team can change who has access to a tool without changing who may decide. A description that ties the two together can make a change of access look like a transfer of authority.

## What changes with access?

Consider a fictional policy for approving publication of article A, revision 1, within editorial release. Both editors have the same editing expertise. The recorder accepts a supplied decision and returns a receipt.

| Editor | Access to recorder | Right to approve |
| --- | --- | --- |
| Jules | Yes | Explicitly denied |
| Mira | No | Granted |

Jules can submit a decision to the recorder. A receipt shows that the operation was recorded. It tells us nothing about who was entitled to approve. Mira may approve this revision but cannot record it through this tool.

Give Mira access and she gains a way to record her decision. Her right to approve stays the same. Now remove the explicit denial for Jules, leaving no grant either. Jules still has access, but permission is **unknown**. A new revision also needs its own evidence of authority. The [authority rules](README.md#authority) bind a decision to its subject and scope.

## What belongs together?

A **role** names an outcome and its boundary. An **agent** performs the role. When a new editor takes over the work of identifying unsupported claims, the team can change the assignment and keep the same responsibility.

A **skill** describes expertise, such as evaluating a source. A **tool** exposes an operation, such as looking up that source. An agent’s access is a separate fact. An optional enabling skill reference explains how the agent uses expertise with the tool. It grants neither access nor **authority**, the right to make a particular decision.

A **procedure** states the required steps, their order and the condition for completion. An editor might have to check the source before recording a finding. Seeing the finding alone cannot establish that the check happened first.

## Would one entry be simpler?

A team could keep one self-contained entry per editor with separate fields for duties, skills, operations and decision rights. Readers could check one person’s full remit in place. If assignments rarely change and each editor has unique duties, this could be easier to maintain.

But if ten editors share a duty, a change to its boundary could require ten edits. One stale copy could suggest an exception nobody intended. ASXP lets those assignments refer to a single role. That saves repeated edits at the cost of following references and checking that they still resolve.

Which cost matters more? Give readers both descriptions after a reassignment and a change of access. Ask who owns the outcome and who may decide. If readers catch stale duties and mistaken permissions just as often with individual entries and need less time to maintain them, the case for separate references weakens.

## Status and limits

ASXP is a proposal for discussion. It describes human or software agents without requiring AI or a particular runtime. A declaration alone cannot show that a system enforces a rule, that an operation is available now or that work has finished.

The [integrated example](consistency.md#editorial-example) explores one policy. How much evidence would justify saying that two systems preserve the same meaning? What, if anything, should they exchange? Those questions remain open. This proposal defines no exchange process.
