# Conceptual model

A gallery wants to borrow *The Crossing*. In the original story, Ana checked the file and the curator declined the loan. Imagine the moment before that decision again. This time a program called Finch takes Ana’s place at the museum and reports no missing documents. Would you let the van leave?

<figure class="handover">
<figcaption>The Crossing · Spring loan</figcaption>
<div><strong>Finch</strong> Which documents are missing?</div>
<div><strong>Curator</strong> May this painting travel?</div>
<p>Even a perfect answer to the first question leaves the second open.</p>
</figure>

There is a second problem. Did Finch actually check the file? To see what the museum has agreed to, start with three declarations describing [the handover](consistency.md#the-handover-test).

```text
role file-check owns "report missing documents" within "museum loans"
agent finch kind software named "Finch"
agent finch performs file-check
```

The first two lines give things names. The last line connects them. Read it from left to right. Find the agent called `finch`, follow “performs”, then look up the outcome owned by `file-check`. Now you know **what Finch owes the museum**. You still have no record of a check.

## Six questions

### What survives a handover?

The **[role](README.md#role)** is a responsibility with a boundary. Reporting gaps in museum loan files is the job. Writing “Ana” on a form loses both the result she owes and the limit of her responsibility.

### Who owes the report now?

The **[agent](README.md#agent)** is the person or software that performs the job. A role title leaves the performer open. Erase the last line above and the museum still needs a report, but nobody in those lines owes it. Restore the line and Finch does.

### Can Finch tell a quote from a certificate?

A **[skill](README.md#skill)** is reusable knowledge or craft. Ana knows how to spot a quote that promises a price without providing insurance. Her expertise can help her check any loan. Assigning Finch her role tells us nothing about its ability to make that distinction.

### How does Finch get the documents?

A **[tool](README.md#tool)** offers an operation. Give the archive a request number and it returns the attachments. Finch could retrieve every page and still mistake the quote for proof of cover. Even a program that can tell the difference needs its own archive access. And an access statement cannot tell us whether the archive is online.

### What would count as finishing?

The **[procedure](README.md#procedure)** sets the order and the condition for completion. Compare the attachments with the requirements, then record the gaps. The museum needs the comparison followed by a recorded result, even if the list is empty. A checklist can specify this order without teaching anyone to judge a certificate. An expert could skip a step.

### Who can say yes to the loan?

**[Authority](README.md#authority)** is the right to make a particular decision about a subject within a boundary. The curator may approve this loan for spring. Finch’s report supplies information for that decision. Even a receipt showing the report was filed cannot authorize the trip.

## Try changing the job

Suppose the museum now asks Finch to **approve every loan with a complete file**. Would you edit the line that says who performs the check?

Keep that line. It already assigns the check to Finch. Approval adds a different responsibility. The museum would need to describe that responsibility, assign it and address who may decide. Under the [original museum policy](consistency.md#a-painting-goes-on-loan), only the curator may approve. A new job title alone cannot change that restriction.

Compare the [assignment rule](README.md#agent-grammar) with the [decision rule](README.md#authority-grammar). If you think a complete file should itself count as approval, [show where the museum would need to say so](consistency.md#challenge-a-clause).

## A release review

What if the original performer *did* have the right to decide? At a newspaper, Mira takes leave before the **Release desk** releases article A. Lee takes over her assignment. May Lee now approve the article?


<figure class="handover">
<figcaption>Release desk · One assignment changes</figcaption>
<div><strong>Before</strong><b>Mira</b> performs release approval</div>
<div><strong>After</strong><b>Lee</b> performs release approval</div>
<p>The duty stays with the role. The grant still names Mira. Lee’s right to approve remains <strong>unknown</strong>.</p>
</figure>

Here the editors work under a different policy from the **Split desk** in the [access comparison](consistency.md#what-changes-with-access). Mira starts with both access and authority, as in the [integrated example](consistency.md#editorial-example). Lee is a third agent. All we know about Lee before the handover is that Lee exists.

Start **before** the handover. Read each numbered line as a sentence, or use the [same nine sentences in words](#relationships-in-words). Its middle label names the relationship. Only “then” orders actions. For the handover, change the name in line 1 alone.

<figure class="relations" aria-describedby="relationships-in-words">
<figcaption>Release desk · Article A · Revision 1 · Editorial release</figcaption>
<p>Assignment and duty</p>
<div><b>Mira</b><span>performs</span><b>Release approval</b></div>
<div><b>Release approval</b><span>owns</span><b>Approval decision for this revision and release</b></div>
<p>Expertise and operation</p>
<div><b>Mira</b><span>can apply</span><b>Source analysis</b></div>
<div><b>Approval recorder</b><span>offers</span><b>Record a supplied decision, revision and scope for a receipt</b></div>
<div><b>Mira</b><span>has access to</span><b>Approval recorder</b></div>
<div><b>Mira’s use of the approval recorder</b><span>enabled by (optional)</span><b>Source analysis informing the supplied decision</b></div>
<p>Procedure</p>
<div><b>Approval review</b><span>requires</span><b>Check source then record decision</b></div>
<div><b>Approval review</b><span>has completion condition</span><b>Decision recorded</b></div>
<p>Decision right</p>
<div><b>Mira</b><span>may decide</span><b>Approve publication of this revision for editorial release</b></div>
</figure>

Compare lines 1 and 9. Both start with Mira. One connects her to the job, the other to a particular decision. Changing the first connection leaves the second intact. An editor can hold a grant even when someone else has the duty.

[Try changing one line](#change-one-fact) or read what each connection means below.

## Relationships in words

1. Mira performs the release approval role. The assignment identifies the performer without transferring any rights.
2. The role owns the approval decision for article A revision 1 within editorial release. The duty can remain vacant.
3. Mira can apply source analysis to evaluate the evidence. That capability cannot show she checked this source.
4. The approval recorder records a supplied decision, revision and scope and returns a receipt. It cannot choose the decision.
5. Mira has access to that recorder. This gives her a means to submit the operation without guaranteeing success.
6. Mira’s use of the recorder has an optional [enabling skill reference](README.md#enabling-skill). It explains how source analysis informs the supplied decision. It supplies no evidence of expertise, access, readiness or authority on its own.
7. The approval review procedure requires checking the source before recording the decision. It assigns nobody.
8. The procedure’s completion condition is that the decision is recorded. A record alone cannot prove the required order. Both order and completion must hold.
9. Mira may approve publication of article A revision 1 within editorial release. That grant leaves other revisions open and cannot prove that she acted.

## Change one fact

Start each trial from the original Release desk policy. The numbers refer to the same lines in the written account.

- **Replace Mira with Lee in line 1.** Assume Lee is a declared agent with no other facts. Lee now performs the role. Its outcome and steps stay fixed. Lines 3, 5 and 9 still concern Mira. Lee’s expertise, access and authority are unknown.
- **Erase line 1.** Nobody is assigned here. Line 2 still names the duty and lines 7 and 8 still define the procedure. Mira keeps her independently stated capabilities and grant.
- **Erase line 6.** Only the explanation disappears. Every other line survives.
- **Replace line 5 with an explicit denial.** Keep line 6. The denial contradicts a claim that Mira can use the recorder. An explanation cannot restore access.
- **Break line 6.** Point it at an undeclared skill and the reference fails to resolve. Reverse it into “source analysis grants recorder access” and it fails too. A skill cannot grant access. The access statement must concern an agent and a tool.
- **Vary line 9.** Omit it and permission is unknown. Replace it with a denial and permission is denied. A denial alongside the grant for the same agent, decision, subject and scope creates a conflict. Without an applicable resolution rule the conflict stays open, whichever appears last.

## What would settle the handover?

Read the [authority rule](README.md#authority-grammar). A grant naming Lee for article A revision 1 in editorial release would settle who may approve that version, provided no conflicting denial applies. It would leave Lee’s ability to operate the recorder open. A receipt might settle whether the recorder ran. It could never supply that missing grant.

Now ask whether Lee could attempt the operation under the [desk’s four conditions](consistency.md#integrated-consistency-report). Which three additional facts would the desk need, even with a valid grant?
