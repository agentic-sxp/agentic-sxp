# Agentic Specification Exchange Protocol 0.1 (Khameleon)

The Agentic Specification Exchange Protocol (ASXP) describes named agents and required properties of their native authoring mappings. An agent declaration can carry standing instructions, references to resources, available tools, a human gate on a tool, and routes to other agents. The semantics apply within the target contexts a profile explicitly admits. This is an authoring specification. Tool implementations, provisioning, model behavior, credentials, runtime orchestration, state storage, and communication protocols are supplied elsewhere.

The rules R01–R11 define the authoring syntax and its obligations. The [grammar definitions](DEFINITIONS.md) define the entities, relationships, and boundaries those rules refer to.

## R01 · Exchange and version

A 0.1 document is a single UTF-8 JSON object with no byte-order mark. Use [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259) syntax. Decoded strings consist of Unicode scalar values. Reject repeated decoded keys at every object depth, including spellings that differ only by a JSON escape. Object member order has no meaning. The required `version` must be the string `"0.1"`. A reader applying this version rejects any other value.

## R02 · Declaration shape and identity

The abstract shapes below are closed. Names preceding a colon are literal JSON member names, except in `Map<Key, Value>`, where keys are names supplied by the author. A trailing `?` denotes an optional member. Every other member is required. `Text` is a string with at least one decoded scalar value. `Id` is an ASCII string matching the entire pattern `[a-z][a-z0-9]*(?:-[a-z0-9]+)*`. `UniqueList` contains distinct items and has no priority order. A supplied optional field must match its stated type. JSON `null` does not mean omission.

```text
Document   = { version: "0.1", agents: NonemptyMap<Id, Agent>,
               mcpServers?: Map<Id, Server> }
Agent      = { instructions: Text, description?: Text, model?: Id,
               skills?: UniqueList<Id>, tools?: Map<Id, Tool>,
               delegations?: Map<Id, Delegation> }
Tool       = { mcp?: { server: Id, operation: Text }, approval?: "human" }
Server     = { transport?: "stdio" | "streamable-http" }
Delegation = { agent: Id, mode: "call" | "transfer",
               context: "request" | "conversation" }
```

The agent map key is the agent identity within this document. The server map key is a separate document-local server identity. Ordinary tool keys and delegation keys each use their own namespace within the declaring agent. The same spelling across namespaces names distinct entities. Within a namespace a name has one meaning. No field defines a document-wide entry agent. A profile identifies the native entry or selected artifact for the agent being mapped.

## R03 · Standing instructions and purpose

Supply `instructions` as authored standing guidance for the identified agent. Preserve the decoded text, including internal line breaks and Unicode. Native delimiters and reversible encoding are allowed. The profile must establish that an equivalent text reaches the standing-instruction position in the stated context. Use of a different text, translation of the instructions, or placement only as a user input fails this requirement. Instructions express intended behavior. They confer no authorization or guarantee of a generated answer.

An optional `description` is advisory purpose or selection metadata. Record any target loss or approximation of this field. Managed system instructions and independently applied policies may coexist with the agent's guidance. A mapping must identify native overrides capable of replacing the required guidance in the admitted context.

[Agent, role, and instructions](DEFINITIONS.md#agent-role-and-instructions)

## R04 · References and binding scope

`delegations.*.agent` resolves to an agent map key and `tools.*.mcp.server` resolves to a server map key in this document. The document is invalid when a local reference is missing. A delegation must resolve to an agent other than its declaring agent. Cycles between distinct agents are allowed. They define routes, with no scheduler or termination guarantee.

Models, skills, ordinary operations without an MCP association, and connections for referenced MCP servers use external bindings. Model and skill references are document-scoped. A tool without an MCP association uses its tool key as the ordinary operation reference in the declaring agent's binding scope. A declaration using an unresolved external reference may be well-formed. A successful mapping requires documented resolution to the intended requirement, artifact, or operation.

[Document and scope](DEFINITIONS.md#document-and-scope)

## R05 · Model selection

If `model` is omitted, the author leaves model selection to the target or its deployment. A supplied identifier names the same author-approved contract revision for every profile of the same source revision. Each effective model choice used to execute that agent's instructions in the admitted context must satisfy that contract. A different native selector is permitted when it preserves the requirement.

[Model requirement and model binding](DEFINITIONS.md#model-requirement-and-model-binding)

## R06 · Skills

Each `skills` entry references a named [Agent Skills](https://agentskills.io/specification) package made available to that agent. Use the bound package identity and document how the agent can use its instructions and referenced resources. Eager loading and progressive discovery are both possible. Omission and an empty array add no required skill. Neither form constrains other available packages. A skill reference or annotation confers no ordinary tool exposure, invocation authorization, or exemption from approval.

[Skill package](DEFINITIONS.md#skill-package)

## R07 · Ordinary tool exposure

With `tools` omitted, there is no ASXP constraint on ordinary tool exposure. A supplied map requires exactly its bound ordinary operations to be exposed to this agent as invocable capabilities in the admitted context. An empty map requires zero. Exposure concerns the operations available to request, subject to independent permission and approval when they are invoked. The map does not schedule an operation or grant its effective authority.

Within one agent, two tool entries with the same explicit MCP server key and operation string are invalid. Distinct tool entries must also resolve to distinct registered operations in the target. Native aliases of one declared operation must all preserve its binding and applicable gate. A native capability used solely to invoke a declared delegation is accounted for by that route. Other ordinary operations, including callable built-ins and automatically injected capabilities, remain subject to the exposure requirement.

[Ordinary operation and its exposure](DEFINITIONS.md#ordinary-operation-and-its-exposure)

## R08 · MCP operation binding

A referenced `mcpServers` entry denotes a single logical MCP connection. If it names `transport`, the binding must use that standard transport. Omission leaves transport choice to the binding. Unreferenced entries do not require connection or discovery.

Each `mcp` tool association resolves to the registered operation identified by the bound server's operation namespace and the exact, case-sensitive operation name. The binding supplies the server endpoint or command, credentials, MCP wire negotiation, and native schemas. Exposure and authorization are governed independently.

[MCP server and operation](DEFINITIONS.md#mcp-server-and-operation)

## R09 · Human approval

`approval: "human"` requires an authorized human's affirmative decision for one specific proposed attempt. The proposal identifies the agent invocation, attempt, registered operation, effective binding, and effective arguments shown after defaults and transformations. At admission to start, the decision must still match, the human must still be authorized, and independent execution policy must permit the invocation. Starting consumes the permission given by the decision. A changed proposal or a new attempt requires a fresh decision. Omission adds no author-required gate.

[Approval, proposal, and authority](DEFINITIONS.md#approval-proposal-and-authority)

## R10 · Delegation and input context

Each declared route makes its resolved destination available under its declared mode and input policy. A `call` opens a child response scope whose success or failure returns to the declaring invocation. A `transfer` changes the active invocation within the current scope and preserves its recipient. A child scope can therefore transfer to a different agent while its outcome still goes to its original caller.

`request` forwards only the deliberately supplied argument. `conversation` additionally forwards the ordered user and agent messages actually visible in the declaring invocation at the route point. A route grants no tool authority and carries no approval decision.

[Delegation, response scope, and context](DEFINITIONS.md#delegation-response-scope-and-context)

## R11 · Profile conformance and diagnostics

Reject malformed declarations independently of mapping. A profile records the source revision, target surface and release or dated service context, effective identities and bindings, deployment assumptions, and enforcement owner. It must preserve each hard requirement throughout the context it admits. A known violation makes the proposed mapping Unsupported, an unresolved requirement makes it Unknown in the absence of a known violation, and only documented checkable prerequisites can justify Conditional. With every requirement established in context the mapping is Exact. Preserve diagnostics for all affected requirements.

[Mapping outcomes](DEFINITIONS.md#mapping-outcomes)

## Smallest worked declaration

```json
{
  "version": "0.1",
  "agents": {
    "summary-reviewer": {
      "instructions": "Review the supplied summary for missing evidence and reply with a concise list."
    }
  }
}
```

The key selects a logical agent. Only identity and standing guidance are scoped requirements in this example. The admitted target supplies the model and any ambient tool behavior.
