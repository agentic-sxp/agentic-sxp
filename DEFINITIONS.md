# ASXP 0.1 (Khameleon) · grammar definitions

This reference defines the entities and relationships of the 0.1 grammar. The [specification](SPEC.md) defines the authoring syntax and links each rule to its meaning here. Profiles describe concrete uses of these definitions in a native authoring context.

## Document and scope

A **document** is one versioned set of named agent declarations and optional named MCP server requirements. It contains at least one agent. An agent is selected by its document-local identifier. A profile identifies the native entry or selected artifact. The document has no special root agent.

A **source definition revision** consists of the authored document and the author's fixed external requirement assignments for it. Changing a model contract assignment changes the source definition revision even when the JSON text remains the same. A profile records which source revision it maps. This reference does not prescribe a revision ID format.

A **profile** describes a proposed mapping to a specified product, authoring surface, release or dated service context, loader, and deployment conditions. Its **admitted context** is the set of configurations and invocation paths that the mapping includes. Profile claims apply throughout that context. A deployment owner can narrow a context by stating restrictions that the target or surrounding deployment can actually maintain.

| Name | Scope | Resolution |
| --- | --- | --- |
| Agent key | Document | Names exactly one declared agent. A delegation destination must resolve here. |
| MCP server key | Document | Names one declared logical MCP server. That declaration is satisfied by a deployment binding when referenced. |
| Tool key | One agent | Names one ordinary operation the agent can request. For a tool without `mcp`, the key is its external operation reference in that agent's binding scope. |
| Delegation key | One agent | Names one route with one destination, mode, and context policy. |
| Model reference | Document | Names one identified revision of an author-approved acceptance contract. The same key has the same contract throughout the source definition revision. |
| Skill reference | Document | Names an identified Agent Skills package requirement. A profile records the package it makes available. |

These are separate namespaces. A string in one kind or scope cannot resolve a name in another. Structural validity requires local agent and server references to resolve. External references express requirements that the deployment may still need to satisfy. A well-formed document can have an unresolved external binding.

## Agent, role, and instructions

An **agent declaration** specifies standing instructions and may specify an advisory description, a model reference, required skill packages, ordinary tool exposure, and delegation routes. A declaration gives the agent a stable logical name within its document. Two invocations of the same declaration can occur in different response scopes or under different admitted deployment conditions.

An **agent invocation** is one execution instance of one declared agent. It has its own effective bindings and authorization context. The same stable agent key may identify multiple such instances. A **role** is the responsibility the author expresses through the agent's instructions and optional description. It has no separate identity, inheritance rules, or permission grants in this grammar. A person acting as an approver is a deployment principal and has no separate agent declaration requirement.

**Standing instructions** are the required authored text supplied as guidance for each invocation of the selected agent. Preserve the decoded text, including internal line breaks and Unicode. Native delimiters and reversible encoding can carry that text. A profile must account for substitutions and overrides that remove or replace it. The optional **description** is advisory purpose or selection metadata. Report approximation or loss of the description. Standing text and description do not authorize actions or promise model outputs.

## Model requirement and model binding

A **model reference** names one author-approved **model acceptance contract**. The contract, identified at a specific revision outside the JSON document, states which effective model selections qualify for the requirement. It may name a specific deployment identity or state conditions that admit multiple selections. Its conditions must be explicit enough to determine whether a candidate selection qualifies. A descriptive name such as `review-model` carries no acceptance criteria by itself.

The author owns the association between each used model reference and the contract revision. All agents and target profiles using that reference in the same source revision use the same contract. A target profile can resolve the reference to a different native selector or provider when the different choice satisfies the same contract. A **model binding** identifies the target-specific choice or selection mechanism and the conditions under which it realizes that contract. A profile records the source revision, reference, contract identity and revision, selection mechanism, scope, and evidence.

A present `model` makes the named requirement mandatory for every effective selection used to execute that agent's instructions. This includes alias resolution, inherited selection, runtime replacement, retries, and fallback within the admitted context. Delegated agents have their own model requirements. Models internal to an external tool or service are outside the declaring agent's model reference. Omission delegates selection to the target or deployment subject to its own constraints. It does not request automatic selection or any particular default.

For example, `review-model` may refer to revision 3 of a contract used by both a local CLI profile and a managed profile. Each can supply a different compatible model. Relabeling revision 4 as the same contract silently changes the source requirement. Changing only a native binding is allowed if the effective choices remain within revision 3. Missing evidence of contract identity or fitness leaves the mapping Unknown. A known admitted selection that violates the referenced contract makes it Unsupported. Provider model categories and the external contract's storage and notation are outside the ASXP grammar.

## Skill package

A **skill package** is an [Agent Skills](https://agentskills.io/specification) package with its own identity and instructions or resources. A skill reference requires the identified package to be available for use by that agent. The binding identifies which package and applicable version are supplied in the admitted context. Eager loading and progressive discovery can both satisfy availability. A namesake is insufficient when it resolves to another package.

`skills` specifies the packages the author requires. An author-specified revision or acceptable version range is part of the external requirement. An omitted or empty list adds no requirement for a package and places no restriction on ambient packages. A skill, its annotations, and the operations it mentions are distinct. Tool exposure, execution permission, and human approval continue to apply independently to a skill's use of a tool.

## Ordinary operation and its exposure

An **ordinary operation** is a capability that the target registers for invocation by an agent. Its identity comes from the operation's authoritative registry or service namespace, with the registered operation identifier in that namespace. The **tool key** is the author's name for the operation within an agent. A **tool binding** resolves that key to the intended registered operation and supplies the effective invocation context, such as a connection, principal, schema, and argument handling.

The author determines which ordinary operation a reference denotes. A name such as `check-links` does not specify input or effect by itself. A profile identifies the native operation and shows how it fulfills the referenced requirement. Naming a different registered operation the same way does not preserve the binding.

An **alias** is another entry point to the same registered operation. Two ordinary operations may produce overlapping effects while retaining separate registered identities. Names, UI labels, endpoint addresses, and credentials alone do not prove that two entry points address distinct operations. A different tenant or service can establish a separate operation namespace when the binding identifies its independent registration authority.

Within one agent, declare each operation once. Two entries with the same explicit MCP server key and exact operation string are invalid. Distinct references that the proposed target binding resolves to the same registered operation make that mapping Unsupported. If the required distinction cannot be established, the mapping is Unknown. Different agents may bind the same operation and give it different approval requirements for their respective invocations.

**Exposure** makes an ordinary operation available for the agent to request. It is separate from permission to execute a particular invocation. With `tools` omitted, the author leaves ordinary exposure unconstrained. With `tools` supplied, the exposed ordinary operations in the admitted context must be exactly the bound operations in the map. `tools: {}` requires zero. Hidden, built-in, or automatically injected operations count if the agent can request them. Registration, discovery or declaration alone does not establish exposure.

A target may use multiple native aliases to carry one declared operation only if each admitted alias resolves to that same operation and preserves its conditions, including any approval gate. If an admitted native alias reaches the operation without the required gate, the mapping is Unsupported. An interface used solely to invoke a declared delegation is accounted for by that route. Other ordinary operations available through the same interface remain subject to the tool set. Exposing a tool schedules no operation and grants no invocation authority.

## MCP server and operation

An **MCP server declaration** is a named logical requirement for a server binding. It can name a required `stdio` or `streamable-http` transport. Omission of transport leaves the choice to the binding. Unreferenced servers need no connection or discovery.

An **MCP operation binding** identifies the registered operation by the resolved server's operation namespace and its exact, case-sensitive operation name. The endpoint or command, server credentials, protocol negotiation, and native schemas are supplied by the deployment under [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). A reconnect or proxy label may still reach the same operation namespace. A server reference or discovery result exposes no additional operation. Approval and execution authority still depend on the bound invocation.

For example, `editorial/search` and `archive/search` can name distinct operations when they resolve to independent namespaces. If both resolve to the same namespace and registered `search`, they cannot be two declared tools of the same agent. If the YAML, JSON, or SDK used by the target also requires a unique native alias, the profile must meet that constraint separately.

## Approval, proposal, and authority

A **tool attempt** is one proposed start of an ordinary operation by a specific agent invocation. A **proposal** identifies the invocation, the attempt, the registered operation and its effective binding, and the effective arguments. Effective arguments are the values submitted to the executor after defaults and transformations. The approver must be shown those values. An encoding change that preserves the effective values and binding does not create a new proposal by itself.

An **approval** is an affirmative decision from an authorized human on one proposal. `approval: "human"` requires the target to establish all of the following at admission to start:

1. The decision covers the proposal that will actually start, including its effective binding and arguments.
2. The human was authorized to approve that proposal and remains authorized at admission. Applicable execution policy independently permits the invocation.
3. This start consumes the decision's permission to authorize an attempt. A later start cannot reuse that permission.

An absent, pending, denied, mismatched, or consumed decision does not permit the start. A changed effective operation, binding, or argument requires a new decision. A distinct retry is a new attempt. A policy change matters if it makes the decision or execution ineligible. Policy reconfiguration that preserves authorization does not by itself change the proposal. Storage, authentication mechanisms, expiry policy, and delivery mechanics are deployment concerns. The grammar constrains admission to start. It does not promise exactly-once effects.

The guarantee follows the declared operation and its admitted aliases for this agent invocation. It does not prescribe approval for every separately registered operation capable of a similar effect. Omission of the field adds no author-required gate and leaves native gates in force. A human role in prose, a message requesting permission, and an authenticated connection do not constitute a proposal-bound decision.

## Delegation, response scope, and context

A **delegation route** makes one distinct destination agent available to the declaring agent in one declared mode with one input policy. The destination resolves to an agent in the same document. The route defines behavior if selected. It sets no activation trigger, scheduling order, retry policy, or termination promise. Routes among different agents may form cycles. A self route is invalid.

A **response scope** is the responsibility to produce one outcome for a fixed recipient. The active invocation owns that scope. A host-started invocation has the host's original response recipient. Success and failure are distinct terminal outcomes. Different response scopes can coexist.

| Mode | Scope and recipient | Response ownership |
| --- | --- | --- |
| `call` | Opens a child response scope with the declaring invocation as recipient. If the child scope completes, its success or failure is delivered to that invocation. | The caller retains its existing scope. The destination initially owns the child scope. |
| `transfer` | Continues the current response scope and preserves its recipient. It creates no child scope and no return to the transferor. | The destination assumes ownership of the current scope. Completion is delivered to that scope's recipient. |

If A calls B and B transfers to C, C takes B's ownership of the child scope. C's success or failure goes to A. A continues to own the enclosing response. B has no implicit continuation. Returning a child outcome to an invocation does not restore ownership of a different scope that invocation has already transferred. The response scope is a definition of responsibility. It adds no JSON field or execution mechanism.

A transfer changes ownership when the destination invocation becomes active. A refusal or failed launch leaves the existing owner in place. A failure after activation follows the recipient of the active response scope. The deployment supplies refusal and launch diagnostics.

The **request** is the argument deliberately supplied by the caller when invoking the route. Under `request`, only that argument is forwarded from the source. It may deliberately quote a prior message. History added automatically by the route or host counts as forwarded history regardless of the native field carrying it. Under `conversation`, the destination additionally receives the ordered user and agent conversation messages actually visible in the declaring invocation when it selects the route. Preserve roles and content. This can include context previously forwarded to that invocation. It does not imply access to another invocation's complete or hidden history.

The context boundary concerns what passes through the route. Logs, independently bound destination state, unrelated data access, tool records, and agent instructions have separate origins. The destination uses its own instructions, model, tools, and effective authority. A route transfers no tool permission, human decision, or pending approval to the destination.

## Mapping outcomes

A **mapping** relates a well-formed source declaration to a native definition in an admitted context. Record the effective binding, selection, enforcement owner, and evidence for each required property. A generated native ID or spelling conversion must still unambiguously select the intended definition or operation. A profile accounts for collisions within each native namespace even when the source has distinct namespaces. **Validity** concerns the document grammar and its local rules. A mapping verdict concerns whether a particular target can preserve the requirements.

| Verdict | Whole mapping meaning |
| --- | --- |
| **Unsupported** | A known target limitation or conflict defeats a requirement. Keep diagnostics for other unresolved requirements as well. |
| **Unknown** | There is no demonstrated conflict, but the available evidence cannot establish at least one required property. |
| **Conditional** | Each required property can be preserved if named, documented prerequisites hold. State who checks each one, at what boundary, and what happens if it fails. |
| **Exact** | All required properties are established in the named context. Report losses of advisory material separately. |

Report the agent, affected field or requirement, target context, and supporting evidence or missing premise. A partial mapping names the fragment it covers and preserves the whole-document verdict. These verdicts describe preservation of the specified requirements. The method used to obtain evidence belongs to the profile record.
