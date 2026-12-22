# Conceptual model

The **Agentic Specification Exchange Protocol (ASXP)** governs the exchange of agent specifications. An author declares how people and software share work. An interpreter determines which claims those declarations support. The model separates responsibility for an outcome, the ability to produce it and the right to make a decision.

A specification defines entities and states relationships between them. Each relationship has a direction and a **type**. The type determines what can appear at each end and what the relationship means. This lets an interpreter distinguish an assignment from a grant of authority even when both concern the same agent.

## Responsibility and assignment

A **[role](https://agentic-sxp.github.io/agentic-sxp/role.html#role)** defines an outcome and the boundary within which someone owes that outcome. Its identity is independent of its performer. The role can remain defined while vacant.

An **[agent](https://agentic-sxp.github.io/agentic-sxp/agent.html#agent)** is a person or software system capable of performing work. An assignment connects an agent to a role. It identifies the performer without establishing competence, access, decision rights or completion.

[Worked examples of assignment and vacancy](https://agentic-sxp.github.io/agentic-sxp/examples.html#assignment-variants)

## Expertise and access

A **[skill](https://agentic-sxp.github.io/agentic-sxp/skill.html#skill)** is reusable knowledge or craft. A capability statement identifies the expertise an agent can apply. Instructions may teach that expertise. A procedure specifies the work required. Neither establishes that the agent has the skill.

A **[tool](https://agentic-sxp.github.io/agentic-sxp/tool.html#tool)** defines an operation, its input and its result. Access states whether an agent can use that tool. The operation has the same definition for every agent. Declared access gives no assurance that the operation is currently available or will succeed.

An **[enabling skill](https://agentic-sxp.github.io/agentic-sxp/enabling-skill.html#enabling-skill)** reference explains how expertise supports an agent’s use of a tool. This optional relationship points from that use to the skill. The explanation supplies neither the capability statement nor the access grant.

[Worked examples of capability, access and enabling references](https://agentic-sxp.github.io/agentic-sxp/examples.html#access-variants)

## Procedure and completion

A **[procedure](https://agentic-sxp.github.io/agentic-sxp/procedure.html#procedure)** specifies required steps, their order and the condition for completion. Evidence of completion must account for both the required sequence and the final condition.

The procedure defines no performer. Assignment alone selects no procedure. A local policy must establish which procedure applies to a role. An interpreter needs that policy before applying the procedure to an assignment.

[Worked examples of procedure applicability](https://agentic-sxp.github.io/agentic-sxp/examples.html#procedure-variants)

## Decision authority

**[Authority](https://agentic-sxp.github.io/agentic-sxp/authority.html#authority)** specifies whether an agent may make a particular decision on a given subject within a defined scope. A grant applies only where all these terms match. Responsibility states what the agent owes. Authority determines which decisions the agent may make. Executing an operation establishes neither a grant nor its enforcement.

[Worked examples of decision scope and conflicting rights](https://agentic-sxp.github.io/agentic-sxp/examples.html#authority-variants)

## Relationship map

Read each row from the subject through the relationship to its target. Only the procedure specifies the order of work.

[Text equivalent of the map](https://agentic-sxp.github.io/agentic-sxp/model.html#relationships-in-words)

<figure class="relations" aria-describedby="relationships-in-words">
<figcaption>Affirmative relationships · Each requires an explicit declaration</figcaption>
<p>Responsibility and assignment</p>
<div><b>Agent</b> <span>performs</span> <b>Role</b></div>
<div><b>Role</b> <span>owns</span> <b>Outcome within a boundary</b></div>
<p>Expertise and access</p>
<div><b>Agent</b> <span>can apply</span> <b>Skill</b></div>
<div><b>Tool</b> <span>defines</span> <b>Operation with input and result</b></div>
<div><b>Agent</b> <span>has access to</span> <b>Tool</b></div>
<div><b>Agent’s use of a tool</b> <span>is supported by</span> <b>Skill (optional reference)</b></div>
<p>Procedure and completion</p>
<div><b>Procedure</b> <span>requires</span> <b>Ordered steps</b></div>
<div><b>Procedure</b> <span>specifies</span> <b>Completion condition</b></div>
<p>Decision authority</p>
<div><b>Agent</b> <span>may decide</span> <b>Decision on a subject within a scope</b></div>
</figure>

## Relationships in words

These rows describe affirmative statements. They grant nothing by default. See [interpretation and limits](https://agentic-sxp.github.io/agentic-sxp/model.html#interpretation-and-limits) for denials and missing information.

1. An agent performs a role. This identifies the performer.
2. A role owns an outcome within a boundary. This defines the duty.
3. An agent can apply a skill. This identifies available expertise.
4. A tool defines an operation with an input and a result. This describes what it does.
5. An agent has access to a tool. This establishes access for that agent.
6. An agent’s use of a tool can refer to a skill. This optionally explains how the skill supports the operation.
7. A procedure requires steps in a specified order. This constrains the sequence of work.
8. A procedure specifies a completion condition. This defines the required final state.
9. An agent may make a decision on a subject within a scope. This bounds the grant.

## Interpretation and limits

Check each declaration against the [grammar](specification.md). Resolve each reference to exactly one entity of the required type. A missing target, an ambiguous reference or a target of the wrong type invalidates the reference. An omitted optional relationship leaves the other declarations intact.

For a claim about a right, compare all applicable statements. A matching grant supports the claim. An explicit denial contradicts it. Without either, the right is **unknown**. A matching grant and denial together create a **conflict**. Without an applicable resolution rule the conflict remains open. Declaration order gives neither statement priority.

A valid specification establishes what its author declares. Actual behavior requires separate evidence. The [interpretation rules](interpretation.md) distinguish those sources of evidence. The [worked examples](https://agentic-sxp.github.io/agentic-sxp/examples.html#relationship-baseline) apply the map to a complete set of relationships.
