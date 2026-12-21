<a name="proposal"></a>

# How do we describe work that changes hands?

A museum wants software to take over part of its loan desk. “Let it handle loan requests,” says the curator. The developer hears “decide which paintings can travel.” The registrar means “tell us which forms are missing.”

That difference matters before anyone writes code. The museum needs a way to say exactly what work it expects, even if it later replaces the software or brings the job back in-house.

The **Agentic Specification Exchange Protocol** (ASXP) is a proposal for a common language for describing systems of **agents**. An agent is a person or a software system that performs work. An ordinary program qualifies. No AI is required.

Here, a **protocol** is an agreement about how to state facts about the work and what a reader can conclude from them. A written statement is a **declaration**. Together, the declarations form a specification that the curator, registrar and developer can compare with their own understanding of the job.

The ambition behind “exchange” is that others could read the specification and recover the same meaning. How systems might send it to one another, or demonstrate that they preserve its meaning, remains open.

## A painting goes on loan

A gallery asks to borrow *The Crossing* for spring. Start with the result the museum wants. For each request, someone must produce a list of missing documents, even if the list is empty. That responsibility is a **role**. It ends at reporting gaps.

The registrar, Ana, performs the role today. She knows how to distinguish a valid insurance certificate from a quote. That expertise is a **skill**. She can also retrieve attachments from the archive. Retrieval is an operation offered by a **tool**. A colleague could have the same expertise and no archive access.

The museum specifies a **procedure**. First compare the attachments with the requirements. Then record the missing items. The check is complete when the comparison has been made and its result recorded. A blank form by itself could equally mean nobody looked.

Ana finds a quote. She records “insurance certificate missing”. The gallery supplies the certificate and Ana repeats the check. This time she records an empty list. Can the painting leave?

**The file is complete. The loan is still undecided.** Only the curator has **authority** to approve this loan for spring. After reviewing the painting’s condition, the curator declines. The check succeeded even though the loan did not.

## The handover test

Now give the checking role to a program called Finch. Change just the assignment in the description, then ask what else has to be true for Finch to do the job.

<figure class="loan">
<figcaption>The Crossing · Spring loan</figcaption>
<dl>
<dt>Changes</dt><dd>Finch takes Ana’s place as the agent responsible for reporting gaps.</dd>
<dt>Stays fixed</dt><dd>The required result, the order of the checks and the curator’s decision right.</dd>
<dt>Still to establish</dt><dd>Can Finch tell a quote from a certificate? Can it retrieve the attachments and record a finding?</dd>
</dl>
</figure>

Suppose Finch can retrieve every file but treats any insurance document as a certificate. On the first request it would report no gaps. The archive works perfectly and the museum would still get the wrong answer. Naming an agent for a job says what it owes. It gives us no proof that it can deliver.

This is the design claim behind ASXP. **Describe separately the facts that can change separately.** Name each responsibility once, connect a performer to it, then state the expertise, operations, required steps and rights explicitly. To review a description, vary one fact at a time. If an unrelated conclusion changes, look for the rule that connects the two.

## What changes with access?

Take another team. At a newspaper, one colleague says “Jules recorded the approval. Jules must be our approver.” Another replies “Jules records decisions for the whole desk. Who gave Jules the right to make this one?”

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

A **skill** describes expertise, such as evaluating a source. A **tool** exposes an operation, such as looking up that source. An agent’s access is a separate fact. Access connects two of the six concepts, an agent and a tool. It answers “who can use this operation?” without introducing a seventh kind of thing.

An optional **enabling skill** reference adds the reason a particular skill helps with that operation. For example, fact-checking guides which names an editor searches for. Naming that skill helps a reviewer spot a mismatch between the training and the search task. It grants neither access nor **authority**, the right to make a particular decision.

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

The curator now has permission to approve a different loan, loan 42. The exhibition moves to autumn. May the curator still decide? Compare two ways the museum might have written the original grant under [§7.1 Authority](README.md#authority-grammar). In both versions, assume `kim` identifies the curator.

**A · The grant names the season**

```text
agent kim may-decide "approve" on "loan 42" within "spring exhibition"
```

The grant covers spring. Without further evidence, permission for autumn is unknown. That is different from an explicit denial.

**B · The grant names the collection**

```text
agent kim may-decide "approve" on "loan 42" within "permanent collection"
```

If the painting stays in the permanent collection and the loan keeps its identity, the same grant still covers the decision. The season never entered the rule.

Now try to break B. One reader thinks a change of dates creates a new loan. Another follows the unchanged number. They agree on the words but disagree about whether the subject is still the same. Should the museum identify a revision as well as a loan number? Could that invalidate permission even for a spelling correction?

[Search the project’s issues](https://github.com/agentic-sxp/agentic-sxp/issues) for the clause. You can add your case to an existing discussion or open an issue there with a GitHub account. Include the clause link, the two readings and what would change in practice.

Next, [read the three lines that give Finch the job](model.md). Then try the same reasoning at the [Release desk](model.md#a-release-review).
