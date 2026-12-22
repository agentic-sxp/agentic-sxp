<a name="protocol"></a>

# Protocol overview

The **Agentic Specification Exchange Protocol (ASXP)** is a vendor-neutral protocol for declaring and interpreting the organization of human and software agents.

[Minimal assignment and interpretation](https://agentic-sxp.github.io/agentic-sxp/examples.html#minimal-assignment)

The protocol governs both sides of a specification exchange. The **author** states how work is organized using declarations that follow the grammar. The **interpreter** checks those declarations, resolves the relationships between them and determines which claims they support. A person or a software system can perform either function.

Grammar alone cannot establish a right. The agreement check below compares the same declaration set under the same meanings and applicable rules.

## Agreement across systems

Compare results in three stages.

1. **Declaration validity.** Both interpreters check the same declaration set for syntax, reference resolution and meaning under §9.1.
2. **Claim status.** For skill use, tool access or decision authority, both determine claim status under [§9.2](https://agentic-sxp.github.io/agentic-sxp/interpretation.html#scope). Given the same meanings, agent and relationship, and applicable subject and scope, they must agree whether the claim is supported, denied, unknown or in conflict.
3. **Policy result.** Each organization can apply its own conditions to the established facts. Different eligibility decisions can follow from the same claim status. The [policy comparison](https://agentic-sxp.github.io/agentic-sxp/examples.html#change-the-policy) isolates that difference.

If organizations disagree about a subject or scope meaning, they must resolve it separately. ASXP does not infer equivalence from similar wording.

## Interoperability

Systems differ in how they group responsibilities, expertise, access and decision rights. A shared role name can conceal those differences. Copying names between systems leaves the meaning of the assignment uncertain.

ASXP separates the facts that can vary independently. Authors and reviewers can compare specifications relationship by relationship. They can identify which duties, capabilities and constraints each one states, where they disagree and where information is missing.

The protocol applies to people and software, including systems that use both. It requires no particular vendor, runtime or AI model. Its scope is the meaning of a specification. It leaves the format and delivery of messages between systems open.

<a name="what-belongs-together"></a>

## Declaration model

A **declaration** is a statement that defines an entity or a relationship according to the grammar. A specification consists of declarations considered together.

**Responsibility and assignment.** A [role](https://agentic-sxp.github.io/agentic-sxp/role.html#role) defines an outcome and the boundary of the work. An [agent](https://agentic-sxp.github.io/agentic-sxp/agent.html#agent) is a human or software performer. An assignment connects an agent to a role. The role keeps its definition when the assignment changes.

**Expertise and access.** A [skill](https://agentic-sxp.github.io/agentic-sxp/skill.html#skill) describes reusable expertise. A [tool](https://agentic-sxp.github.io/agentic-sxp/tool.html#tool) defines an operation. Access is a relationship between an agent and a tool. An optional [enabling skill](https://agentic-sxp.github.io/agentic-sxp/enabling-skill.html#enabling-skill) reference explains how expertise supports an operation. It grants no access or decision rights.

**Required work.** A [procedure](https://agentic-sxp.github.io/agentic-sxp/procedure.html#procedure) specifies the required steps, their order and the completion condition. The procedure and the assignment are independent. A local policy must establish when that procedure applies to a role.

**Decision rights.** [Authority](https://agentic-sxp.github.io/agentic-sxp/authority.html#authority) states whether an agent may make a particular decision on a specific subject within a defined scope. Responsibility, expertise and access each require separate evidence and confer no authority on their own.

## Interpretation rules

1. **Check the form.** Match each declaration to the [specification](https://agentic-sxp.github.io/agentic-sxp/specification.html#clause-directory). The grammar defines the required words, their order and the kinds of names and values allowed.
2. **Resolve references.** Each reference must identify a unique definition of the required kind. A missing, ambiguous or incorrectly typed reference fails this check even when the statement has the right form.
3. **Determine applicability.** Match the exact relationship under review. A decision right depends on the agent, decision, subject and scope together.
4. **Preserve uncertainty.** Distinguish an explicit denial from missing information. Without an applicable grant or denial the right is unknown. A matching grant and denial conflict. Only an applicable, explicit resolution rule can settle that conflict. Declaration order gives no priority.

These rules distinguish a malformed statement, an unresolved reference and a valid specification that leaves a question unanswered. The [worked examples](consistency.md) document the resulting judgments.

<a name="would-one-entry-be-simpler"></a>

## Design tradeoffs

Separate definitions let several assignments share a single responsibility. Changing the responsibility requires one edit. The cost is that readers must follow references and authors must maintain their integrity.

A self-contained record for each agent makes individual responsibilities easier to inspect. It can suit stable systems with little shared work. Repeating shared duties introduces a risk of inconsistent updates. Generating individual records from shared definitions reduces that risk, but readers still need to know whether a record preserves all applicable constraints.

The benefit of separation depends on whether it reduces errors during reassignment and review enough to justify the extra reference checks. Comparative evidence about maintenance effort and missed constraints can inform this design decision.

## Status and limits

**Discussion draft.** The protocol specifies declarations and their interpretation. A valid specification establishes what its author has declared. Actual competence, current tool availability, enforcement and completed work require independent evidence from the system or organization performing the work.

ASXP defines no transport, execution engine or automatic translation between implementations. The evidence needed to establish equivalent behavior across systems remains open. Authors also need to define when a change to a subject preserves its identity for a decision.

## Contributing to the specification

See [Contribute](CONTRIBUTING.md) for how to discuss a clause or propose a change. First use the [clause directory](https://agentic-sxp.github.io/agentic-sxp/specification.html#clause-directory) to locate the rule, then search [repository issues](https://github.com/agentic-sxp/agentic-sxp/issues). Remove the open filter to include closed issues.
