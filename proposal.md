<a name="proposal"></a>

# Who may approve publication?

ASXP is a proposed abstract protocol for describing work among human and software agents. Its most consequential claim is easy to test. Can you change who operates a tool without changing who may decide?

At the **Split desk**, two colleagues disagree.

> “The approval log says Jules recorded it. That makes Jules our approver.”
>
> “Jules records decisions for the whole desk. Who gave Jules the right to make this one?”

Both readers could be looking at exactly the same receipt. To settle the disagreement, we need a statement about the decision itself. A more detailed account of how the recorder works will never supply it.

## What changes with access?

Two editors have equal expertise. The **Split desk** sets the following rules for **article A, revision 1, within editorial release**. The recorder takes a supplied decision and returns a receipt.

| Editor | Access to recorder | Right to approve |
| --- | --- | --- |
| Jules | Yes | Explicitly denied |
| Mira | No | Granted |

These entries describe policy. They tell us nothing about whether anyone requested access or why a restriction applies.

Jules can submit a decision to the recorder. A receipt shows that the operation was recorded. It tells us nothing about who was entitled to approve. Mira may approve this revision but cannot record it through this tool.

Give Mira access and she gains a way to record her decision. Her right to approve stays the same. Now remove the explicit denial for Jules, leaving no grant either. Jules still has access, but permission is **unknown**. A new revision also needs its own evidence of authority. The [authority rules](README.md#authority) bind a decision to its subject and scope.

The [four declarations in §7.2](README.md#authority-example) let you check the table. Read just the two access lines. Both a desk that lets Jules approve and a desk that forbids it would fit those lines. The denial rules out the first desk. This is the information lost when “editor” stands for both rights.

## What belongs together?

A **role** names an outcome and its boundary. An **agent** performs the role. When a new editor takes over the work of identifying unsupported claims, the team can change the assignment and keep the same responsibility.

A **skill** describes expertise, such as evaluating a source. A **tool** exposes an operation, such as looking up that source. An agent’s access is a separate fact. An optional enabling skill reference explains how the agent uses expertise with the tool. It grants neither access nor **authority**, the right to make a particular decision.

A **procedure** states the required steps, their order and the condition for completion. An editor might have to check the source before recording a finding. Seeing the finding alone cannot establish that the check happened first.

The [conceptual model](model.md#a-release-review) uses a separate **Release desk** policy under which Mira can also operate the recorder. Follow what happens when someone takes over her role.

## Would one entry be simpler?

A team could keep one self-contained entry per editor with separate fields for duties, skills, operations and decision rights. Readers could check one person’s full remit in place. If assignments rarely change and each editor has unique duties, this could be easier to maintain.

But if ten editors share a duty, a change to its boundary could require ten edits. One stale copy could suggest an exception nobody intended. ASXP lets those assignments refer to a single role. That saves repeated edits at the cost of following references and checking that they still resolve.

The strongest alternative keeps those independent fields and generates the personal entries from a shared source. That removes the copying problem. In that case the dispute shifts to what a reader can verify from the entry alone. Does a missing field mean the agent lacks permission, or did the export leave something out?

Which cost matters more? Give readers both descriptions after a reassignment and a change of access. Ask who owns the outcome and who may decide. If readers catch stale duties and mistaken permissions just as often with individual entries and need less time to maintain them, the case for separate references weakens.

## Status and limits

ASXP is a proposal for discussion. It describes human or software agents without requiring AI or a particular runtime. A declaration alone cannot show that a system enforces a rule, that an operation is available now or that work has finished.

A useful counterexample would be a decision for which the act of recording **constitutes** approval. If a team restricts the operation to authorized approvers, access and authority might always coincide in practice. Which local rule guarantees that? Would it still hold for a delegate entering yesterday’s decision? If the rule survives the handover, what does the separate grant add?

The [integrated example](consistency.md#editorial-example) explores one policy. How much evidence would justify saying that two systems preserve the same meaning? What, if anything, should they exchange? Those questions remain open. This proposal defines no exchange process.

## Challenge a clause

Try [§7.1 Authority](README.md#authority-grammar) on a different case. A curator may approve a loan for the spring exhibition. A registrar records that decision. The exhibition moves to autumn. Does the grant travel with the loan?

Write down the decision, subject and scope before answering. If the grant names spring alone, autumn permission is unknown. To challenge the rule, show two readings of the same declaration that yield different decisions. Identify the words responsible and the smallest change that would distinguish the readings.
