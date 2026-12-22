<a name="interpretation"></a>

# 9 Cross-cutting interpretation

Interpretation determines whether the declared facts support a particular claim. A valid declaration may leave the claim undecided. An invalid statement cannot establish a denial.

<a name="diagnosis"></a>

## 9.1 Declaration validity

1. **Syntax.** Match the entire declaration to a production. A missing required field or an unsupported relationship fails this check.
2. **Resolution.** Apply the [reference rules](conventions.md#names). Distinguish an absent target, an ambiguous identifier and a target of the wrong kind.
3. **Meaning.** Check the constraints of the matched clause. A syntactically valid description can still violate the required meaning of a field.

Identify the first failed condition and retain independent valid facts. An explanation cannot repair a missing reference or supply an omitted grant.

[Worked access diagnostics](consistency.md#access-diagnostics)

<a name="scope"></a>

## 9.2 Claim status

This table applies only to relationships with explicit negative forms, namely skill use, tool access and decision authority. Evaluate positive and negative statements about the same relationship together. Match the agent and the subject of the relationship. For [authority](README.md#authority-grammar), the decision, subject and scope must all apply.

| Positive statement | Explicit denial | Status |
| --- | --- | --- |
| Present | Absent | Supported |
| Absent | Present | Denied |
| Absent | Absent | Unknown |
| Present | Present | Conflict |

A conflict remains unresolved unless an explicit applicable rule settles it. Declaration order supplies no precedence. A change of subject or scope requires a new comparison. Silence never implies denial.

[Worked scope comparison](consistency.md#loan-scope)

<a name="audit"></a>

## 9.3 Evidence and policy

A claim about completion requires a trace satisfying the [procedure](README.md#procedure-grammar). A claim about decision rights requires an applicable grant. Neither a recorded operation nor evidence of expertise establishes that grant.

A local policy may combine independent conditions for a particular action. Its result applies only under that policy. ASXP does not prescribe a general eligibility test or evaluate arbitrary conditions in free text.

[Worked approval diagnostics](consistency.md#approval-diagnostics)
