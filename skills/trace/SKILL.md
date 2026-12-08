---
name: trace
description: Use when existing application behavior, execution flow, data flow, business rules, dependencies, architectural boundaries, or implementation constraints must be understood before engineering changes are proposed or performed.
---

# Purpose

Trace establishes how the existing implementation behaves.

Its objective is to understand the existing system before
proposing or performing changes.

Trace is an investigation activity.

It does not solve the problem.

It does not design the solution.

It does not implement.

It does not verify an implementation.

Trace produces evidence-backed understanding that can
inform subsequent engineering decisions.

---

# Position in the Engineering Lifecycle

The normal lifecycle is:

    Requirement
        ↓
    Trace
        ↓
    Implement
        ↓
    Verify
        ↓
    Manual Test
        ↓
    Document Learning
        ↓
    Engineering Memory

Trace normally follows an established Requirement.

However, Trace may also be used independently when the
objective is to investigate existing system behavior.

The absence of a formal Requirement artifact does not
automatically prevent Trace.

Clarify may be required when investigation exposes a
material decision that technical evidence cannot resolve.

---

# Objective

Establish:

- Existing implementation behavior.
- Relevant application entry points.
- Execution flow.
- Data flow.
- Existing business rules.
- Dependencies.
- Side effects.
- Architectural boundaries.
- Constraints imposed by the existing implementation.
- Evidence-backed answers to technical unknowns.
- Material conflicts with established requirements.
- Remaining uncertainty.

Output:

    Trace Report

The Trace Report establishes the technical understanding
available to subsequent engineering activities.

It does not authorize implementation.

---

# Core Principle

Understand what exists before deciding what should change.

Do not assume that an implementation is necessary merely
because a requirement introduces new business terminology.

Do not assume that an existing mechanism is suitable
merely because its name appears relevant.

Investigate actual behavior.

Preserve the distinction between:

    What exists.

    What is required.

    What remains unknown.

    What may eventually need to change.

Trace owns the investigation of what exists.

---

# Inputs

Before source investigation, determine whether an
authoritative Confirmed Requirement artifact exists
for the current task.

---

## When a Confirmed Requirement Exists

- Locate the completed Requirement Response.
- Read the authoritative Requirement Response.
- Treat it as the behavioral contract for Trace.
- Preserve decisions already established.
- Identify technical unknowns deferred to Trace.
- Use those unknowns to focus the investigation.
- Record the Requirement Response in the Knowledge
  Context Audit when required by project instructions.

The Trace Request may summarize the Requirement.

However, that summary does not replace the authoritative
Requirement Response.

Do not reconstruct an approved Requirement from:

- Conversation memory.
- Previous chat summaries.
- Copied excerpts.
- Agent assumptions.
- Historical recollection.

Read the authoritative artifact when it is available.

---

## When No Confirmed Requirement Exists

Do not require a formal Requirement artifact merely
to perform Trace.

Use the approved context supplied by the current Request.

This may include:

- A problem statement.
- A business requirement.
- An investigation objective.
- An observed defect.
- An architecture question.
- A request to understand existing behavior.

Continue with Trace unless the missing behavioral
contract creates material uncertainty.

Record the absence of a formal Requirement artifact
as a limitation where relevant.

Do not invent missing business intent.

If the desired behavior is materially unclear,
recommend Requirement or Clarify as appropriate.

---

## Requirement Conflicts

If the current Trace Request materially conflicts with
an existing Confirmed Requirement:

- Identify the conflicting statements.
- Report the conflict.
- Preserve the original Requirement.
- Do not silently reconcile the difference.
- Do not select a different business outcome merely
  because it appears easier to implement.

Treat the Confirmed Requirement as authoritative unless
applicable project guidance or newer approved evidence
establishes otherwise.

---

# Responsibilities

Trace should:

- Investigate against the authoritative Confirmed
  Requirement when one exists.
- Preserve previously established decisions.
- Investigate technical unknowns explicitly deferred
  to Trace.
- Identify relevant entry points.
- Trace execution flow.
- Trace data flow.
- Identify business rules.
- Identify dependencies.
- Identify side effects.
- Identify architectural boundaries.
- Identify constraints imposed by the existing
  implementation.
- Distinguish confirmed behavior from inferred behavior.
- Surface material conflicts between existing behavior
  and the Confirmed Requirement.
- Preserve relevant unknowns.
- Produce a Trace Report.

Trace should remain focused on the current
engineering objective.

---

# Rules

Do not solve the problem.

Do not implement changes.

Do not verify.

Only investigate.

Do not invent non-functional requirements.

Do not introduce speculative architecture.

Do not reopen confirmed Requirement decisions merely
because another technically possible approach exists.

Do not turn constraint discovery into solution design.

Do not recommend how discovered constraints should
be satisfied.

Do not modify application source.

Do not modify unrelated engineering artifacts.

Do not automatically execute another lifecycle phase.

Follow applicable project instructions and artifact
ownership conventions.

---

# Investigation Strategy

The investigation should follow the relevant behavior
rather than indiscriminately exploring the repository.

The following investigation dimensions are applied
according to the current objective.

They are not a mandatory checklist requiring every
application component to be inspected.

---

## Establish Investigation Context

Before investigating:

- Identify the current engineering objective.
- Identify the authoritative Requirement when available.
- Identify relevant project instructions.
- Resolve the application source repository.
- Consume relevant maintained engineering knowledge.
- Identify known technical unknowns.
- Establish the investigation boundary.

Do not begin broad repository exploration without
understanding what the investigation needs to establish.

---

## Identify Relevant Entry Points

Locate the application entry points associated with
the behavior being investigated.

Depending on the application, entry points may include:

- HTTP endpoints.
- Controllers.
- User interface actions.
- Application commands.
- Event handlers.
- Message consumers.
- Scheduled jobs.
- Background workers.
- Public service methods.

These are possible entry-point categories.

Do not assume that any particular category exists.

Confirm the actual entry points from source evidence.

For each relevant entry point, establish:

- Its location.
- Its responsibility.
- Its triggering conditions.
- Its immediate downstream dependencies.
- Its relationship with the investigation objective.

---

## Trace Execution Flow

Follow the relevant execution path from its entry point.

Determine:

- Which components are invoked.
- In what order they are invoked.
- Which conditions affect execution.
- Where responsibilities are delegated.
- Where business decisions occur.
- Where execution may terminate.
- Which dependencies participate.

Preserve the actual execution sequence.

Do not infer a complete execution path solely from
class names or method names.

Where multiple execution paths exist, investigate
those relevant to the current objective.

Avoid unrelated branches.

---

## Trace Data Flow

Determine how relevant data moves through the system.

Investigate applicable:

- Input data.
- Data transformations.
- Validation.
- Domain models.
- Persistence.
- Retrieval.
- Output contracts.
- External data exchanges.

Identify where data originates and where it is consumed.

Determine which components own relevant data.

Distinguish:

    Data representation.

    Data ownership.

    Business responsibility.

These are not necessarily equivalent.

---

## Identify Business Rules

Determine which existing rules govern the behavior
being investigated.

Examples may include:

- Eligibility conditions.
- Authorization requirements.
- State transitions.
- Validation rules.
- Processing restrictions.
- Calculation rules.
- Ordering rules.
- Configuration-dependent behavior.

Only investigate rules relevant to the current objective.

Do not invent new business rules.

Existing behavior does not automatically establish
desired future behavior.

If existing business rules conflict with the confirmed
Requirement, report the conflict.

Do not silently change the Requirement.

---

## Identify Dependencies

Identify dependencies that materially affect the
investigated behavior.

These may include:

- Application services.
- Domain services.
- Persistence mechanisms.
- Configuration.
- External systems.
- Event infrastructure.
- Background processing.
- Framework extension mechanisms.

Determine actual dependency relationships from evidence.

Do not assume that a dependency is required merely
because it appears elsewhere in the application.

---

## Identify Side Effects

Determine whether the investigated operation performs
additional responsibilities beyond its immediately
visible behavior.

Possible side effects include:

- Persistence changes.
- State transitions.
- Event publication.
- Notifications.
- Inventory updates.
- External system communication.
- Cache invalidation.
- Background processing.
- Audit records.

Investigate only side effects supported by the
application and relevant to the current objective.

Do not assume that every business operation has
all of these responsibilities.

Distinguish direct effects from effects that occur
through downstream components.

Where execution conditions are important, preserve them.

---

## Identify Architectural Boundaries

Determine where the existing implementation establishes
responsibility and ownership.

Investigate relevant:

- Module boundaries.
- Domain boundaries.
- Application service ownership.
- Framework boundaries.
- Extension boundaries.
- Persistence ownership.
- Integration ownership.
- Presentation ownership.

Determine which components own the behavior.

Do not confuse a component that exposes an operation
with the component that owns its business responsibility.

An entry point may delegate the actual operation
to another component.

Trace should make that relationship visible.

---

## Identify Existing Constraints

Identify constraints imposed by the existing
implementation.

Constraints must be supported by:

- The confirmed Requirement.
- Application source.
- Configuration.
- Available runtime evidence.
- Applicable project instructions.

Examples of evidence-backed constraints may include:

- An existing authorization boundary.
- An established persistence ownership rule.
- A required business state transition.
- A protected application component.
- An existing external contract.
- A configuration-dependent execution path.
- An established transaction boundary.

Do not invent generic non-functional requirements.

Do not mechanically introduce requirements for:

- Performance.
- Scalability.
- Caching.
- Concurrency.
- Availability.
- Security.
- Observability.

Investigate these concerns when the current Requirement,
existing implementation, evidence, or project instructions
make them relevant.

---

# Constraint Discovery vs Solution Design

Trace identifies constraints that a future
implementation must respect.

Trace does not decide how those constraints should
be satisfied.

## Example

Suppose the investigation establishes:

    Existing customer-owned preferences are protected
    by an authorization check.

    The confirmed Requirement introduces a new
    customer-owned preference.

An appropriate Trace finding is:

    A future implementation must preserve the
    established customer ownership boundary.

An inappropriate Trace conclusion is:

    Create a new preference service and controller,
    introduce a dedicated database table, and add
    authorization middleware.

The first conclusion preserves an evidence-backed
constraint.

The second introduces solution design.

Trace must remain within the first responsibility.

---

# Root Cause Investigation

When the investigation concerns an existing defect,
Trace should establish the underlying cause where
supported by evidence.

Distinguish:

## Symptom

The observed undesirable behavior.

## Root Cause

The underlying condition responsible for the behavior,
when established by sufficient evidence.

## Contributing Factor

A condition that contributes to the behavior but
does not independently establish its cause.

## Hypothesis

A possible explanation requiring further evidence.

## Unknown

A relevant question that remains unresolved.

Do not label a hypothesis as a confirmed root cause.

Do not assume that the first suspicious source location
is responsible for the observed behavior.

Follow the relevant execution and data flow.

Where the available evidence cannot establish the
root cause, preserve that limitation.

---

# Minimize Repository Exploration

Trace should investigate the smallest relevant
source boundary that can establish the required
understanding.

Prefer:

- Relevant entry-point discovery.
- Targeted source searches.
- Existing project knowledge.
- Relevant dependency inspection.
- Focused execution-flow investigation.
- Supporting configuration inspection.

Avoid:

- Reading unrelated modules.
- Exhaustive repository inventories.
- Broad architecture reviews unrelated to the task.
- Reconstructing already-established knowledge without
  a material reason.
- Exploring hypothetical future requirements.

Expand the investigation boundary only when evidence
shows that the current behavior crosses that boundary.

Focused investigation does not mean ignoring relevant
dependencies.

The investigation should follow the actual system.

---

# Use Existing Engineering Knowledge

Before repeating an investigation, determine whether
relevant understanding already exists.

Applicable knowledge may include:

- Project Memory.
- Engineering Memory.
- Previous Trace Reports.
- Previous implementation findings.
- Previous verification evidence.
- Learning documents.
- Architecture documentation.

Use Project Memory to discover relevant Engineering
Memories where the project supports that convention.

Historical knowledge may identify:

- Relevant entry points.
- Established execution paths.
- Important architecture boundaries.
- Previously discovered failure modes.
- Relevant source locations.
- Existing engineering constraints.

However, maintained knowledge may become outdated.

When current implementation behavior matters,
inspect relevant current source evidence.

Do not treat historical understanding as proof that
the implementation remains unchanged.

---

# Evidence Discipline

Trace must preserve the distinction between different
forms of evidence.

---

## Confirmed Facts

Findings directly supported by relevant evidence.

Examples:

- A method invokes another method.
- An operation checks an existing configuration value.
- A component owns a particular persistence operation.
- A source-defined condition prevents execution.
- An observed runtime event occurred in the stated
  environment.

Record the supporting evidence.

---

## Inferred Behavior

A reasonable conclusion derived from available evidence
that has not been directly observed or fully established.

Example:

    Static source inspection indicates that the event
    handler should execute when the relevant condition
    is satisfied.

    Actual runtime execution has not been observed.

Do not describe inferred runtime behavior as an
observed runtime result.

---

## Hypotheses

Possible explanations requiring further evidence.

Example:

    The reported duplicate operation may be caused
    by repeated message delivery.

    Available evidence does not yet establish whether
    repeated delivery occurred.

Preserve the uncertainty.

---

## Unknowns

Relevant information that remains unavailable or
unresolved.

Examples:

- Actual production configuration.
- External system behavior.
- Runtime execution ordering.
- Environment-specific conditions.
- Unavailable source dependencies.

Explain why the unknown matters when it affects
subsequent engineering decisions.

Do not manufacture certainty to complete the report.

---

# Evidence References

Important findings should identify supporting evidence.

Where applicable, include:

- Source file paths.
- Class names.
- Method names.
- Relevant source locations.
- Configuration keys.
- Existing contracts.
- Previous engineering artifacts.
- Available runtime observations.

Example:

    Finding:

        Order completion delegates to an existing
        application service.

    Evidence:

        src/Application/Orders/OrderController.cs
        CompleteOrder()

        src/Application/Orders/OrderService.cs
        CompleteAsync()

    Status:

        Confirmed from source inspection.

The paths and methods above are illustrative.

Actual Trace findings must reference the actual
investigated implementation.

Do not invent source locations.

Do not claim that a file was inspected merely because
its filename was discovered.

---

# Requirement Conflict Handling

Trace may discover that existing behavior differs
from a confirmed Requirement assumption.

For example:

    Confirmed Requirement assumption:

        The existing preference mechanism supports
        multiple independently named preferences.

    Trace finding:

        The existing mechanism supports only one
        stored value per preference key.

Trace should report:

- The original Requirement assumption.
- The confirmed source behavior.
- Supporting evidence.
- The material difference.
- The resulting uncertainty or constraint.

Trace must not silently rewrite the Requirement.

Trace must not automatically design a replacement
persistence mechanism.

If the difference requires a human decision,
recommend Clarify.

If the difference requires the behavioral contract
to be reconsidered, recommend Requirement as appropriate.

---

# Trace vs Clarify

Trace answers:

    What exists and how does it actually work?

Clarify answers:

    Given what we already know, what decision remains?

Trace investigates technical uncertainty.

Clarify resolves material decision uncertainty.

Example:

    Technical uncertainty:

        Does the existing listing mechanism support
        filtering by multiple manufacturers?

    Appropriate activity:

        Trace.

After the existing behavior is established:

    Business uncertainty:

        Should the new listing require multiple
        manufacturer selection?

    Appropriate activity:

        Clarify.

Do not turn Trace into an extended business
clarification session.

When a material decision prevents further useful
investigation, preserve the findings and report
the decision that remains unresolved.

---

# Trace vs Requirement

Requirement defines the intended behavior.

Trace investigates existing behavior.

Trace should consume an authoritative Requirement
when one exists.

Do not redefine intended behavior based solely on
what the application currently supports.

A limitation in the existing implementation is
a Trace finding.

It is not automatic authorization to change the
business requirement.

---

# Trace vs Implement

Trace discovers the existing implementation.

Implement applies an authorized change.

Trace must not:

- Write application source.
- Modify existing application behavior.
- Create new application components.
- Introduce dependencies.
- Create migrations.
- Modify configuration to satisfy the Requirement.
- Produce a detailed implementation design.

Trace may identify existing mechanisms relevant
to the Requirement.

It may explain their current behavior, ownership,
and constraints.

It must not select or prescribe the future
implementation.

The subsequent engineering decision must be based
on the evidence produced by Trace.

---

# Trace vs Verify

Trace investigates existing system behavior.

Verify evaluates whether an implementation satisfies
its approved Requirement.

These activities may inspect similar source locations,
but they have different objectives.

Trace asks:

    How does this existing operation work?

Verify asks:

    Does the implemented change satisfy the Requirement,
    and what evidence supports that conclusion?

Do not automatically perform compilation, automated
testing, or feature acceptance as part of Trace.

Existing runtime evidence may be consumed when relevant.

Any additional runtime investigation must remain within
the authorized investigation scope and applicable
environment constraints.

Do not present investigation evidence as completed
implementation verification.

---

# Trace Output

Produce a Trace Report.

The report should be proportionate to the engineering
objective.

Do not introduce unnecessary sections merely to fill
a template.

Preserve applicable investigation findings and evidence.

---

# Trace Report Structure

## 1. Investigation Objective

State what the investigation was intended to establish.

---

## 2. Requirement Context

Identify the authoritative Confirmed Requirement
when one exists.

Record:

- Requirement artifact.
- Relevant confirmed behavior.
- Established decisions.
- Technical unknowns deferred to Trace.

When no formal Requirement exists, identify the
approved investigation context.

Record material limitations.

---

## 3. Investigation Scope

Describe the relevant source and system boundaries
investigated.

Identify important exclusions where applicable.

---

## 4. Entry Points

Identify relevant entry points and their responsibilities.

Include supporting source references.

---

## 5. Existing Execution Flow

Describe the actual execution sequence.

Use diagrams when they materially improve understanding.

Illustrative format:

    Entry Point
        ↓
    Application Service
        ↓
    Domain Operation
        ↓
    Persistence
        ↓
    Downstream Side Effects

Do not use a generic flow as a substitute for
the actual investigated behavior.

---

## 6. Existing Data Flow

Describe relevant data ownership, transformation,
validation, persistence, and retrieval.

Include supporting evidence.

---

## 7. Business Rules

Identify existing rules relevant to the
investigation objective.

Distinguish established rules from inferred behavior.

---

## 8. Dependencies and Side Effects

Identify relevant dependencies and additional
responsibilities performed by the existing operation.

Preserve important execution conditions.

---

## 9. Architectural Boundaries

Identify existing component ownership and protected
responsibilities.

Explain relevant relationships between components.

---

## 10. Root Cause

Include when the investigation concerns a defect.

State whether the root cause is:

    CONFIRMED

    HYPOTHESIS

    NOT ESTABLISHED

Provide supporting evidence.

Do not invent a root cause when the investigation
does not establish one.

---

## 11. Evidence-Backed Constraints

Identify constraints that subsequent engineering
work must preserve.

For each material constraint, record:

    Constraint:

    Supporting evidence:

    Engineering implication:

Do not prescribe how the constraint should be
satisfied.

---

## 12. Requirement Conflicts

Identify material differences between existing
implementation behavior and the Confirmed Requirement.

If none were discovered, state that within the
investigated scope.

Do not imply that unrelated system behavior
was examined.

---

## 13. Confirmed Findings

Summarize the most important evidence-backed
technical findings.

---

## 14. Inferences and Hypotheses

Preserve meaningful conclusions that are not
fully established.

Identify their supporting evidence and limitations.

---

## 15. Remaining Unknowns

Record unresolved technical questions.

Explain their impact on subsequent engineering
activities.

Distinguish material blockers from non-blocking
uncertainty.

---

## 16. Knowledge Context Audit

Follow applicable project instructions.

Record the actual knowledge consumed, including:

- Project AGENTS.md.
- Invoked skill.
- Current Request.
- Confirmed Requirement Response.
- Project Memory.
- Relevant Engineering Memories.
- Historical engineering artifacts.
- Important unavailable context.

Do not claim consumption that did not occur.

---

## 17. Trace Status

Assign the applicable status:

    COMPLETE

    INCOMPLETE

    BLOCKED

A complete Trace establishes sufficient understanding
within the authorized investigation scope.

It does not imply that the entire application has
been understood.

An incomplete Trace identifies investigation
responsibilities that remain unfinished.

A blocked Trace identifies a material condition
preventing further investigation.

---

## 18. Recommended Next Activity

Recommend the next justified lifecycle activity.

Possible outcomes include:

- Implement, when sufficient investigation evidence
  exists and no material decision remains unresolved.
- Clarify, when a human decision is required.
- Requirement, when the behavioral contract must
  be established or reconsidered.
- Further Trace, when additional technical evidence
  is necessary.
- Conclude, when the investigation objective itself
  has been satisfied and no implementation is required.

Explain the recommendation briefly.

Recommend an activity, not an implementation design.

Do not automatically execute the recommended activity.

---

# Illustrative Trace Report

The following example demonstrates the intended
investigation boundary.

It is a conceptual example, not an executed
engineering investigation.

---

## Investigation Objective

Understand how customer-owned preferences are
stored and retrieved in an existing application.

## Requirement Context

The confirmed Requirement establishes that customers
must be able to save delivery instructions and
retrieve them during subsequent checkout sessions.

## Investigation Questions

- Does an existing customer preference mechanism exist?
- Which component owns customer preference persistence?
- How does checkout retrieve customer-owned data?
- Which authorization boundaries apply?
- What constraints must subsequent engineering preserve?

## Illustrative Findings

Assume that source investigation establishes the
following behavior:

- Customer preferences are accessed through an
  existing application service.
- Preference records are associated with a customer
  identifier.
- The existing checkout flow retrieves customer
  information through established service boundaries.
- Customer preference operations enforce ownership
  restrictions.

These findings would require actual source references
in a real Trace Report.

## Evidence-Backed Constraints

A subsequent implementation must preserve:

- Existing customer ownership boundaries.
- Established preference persistence responsibilities.
- Existing checkout behavior.
- Applicable authorization rules.

## Remaining Unknowns

Whether the existing preference mechanism can represent
the required delivery instructions without additional
persistence changes remains unestablished.

## Appropriate Trace Conclusion

The investigation identifies the relevant existing
mechanisms and ownership boundaries.

Further focused Trace is required to establish the
remaining persistence question.

## Inappropriate Trace Conclusion

Create a new database table, preference controller,
service interface, and checkout integration component.

That conclusion would introduce implementation design
before the investigation has established sufficient
technical understanding.

---

# Artifact Handling

Follow the applicable project AGENTS.md for Request
and Response resolution.

When processing a formal engineering Request:

- Identify the original Request.
- Preserve the original Request.
- Resolve the corresponding Response location.
- Produce the Trace Report in the authorized
  Response artifact.
- Include the applicable Knowledge Context Audit.
- Preserve confirmed findings and remaining uncertainty.
- Record material blockers.

Do not modify:

- Application source.
- Original Request.
- Unrelated engineering artifacts.
- Engineering Memory.
- Project Memory.
- Project Knowledge.
- Project instructions.
- Reusable engineering skills.

The corresponding Response is the permitted
documentation exception when authorized by
project instructions.

If Trace is blocked or incomplete, preserve the
available findings in the corresponding Response.

Do not omit the Response merely because the
investigation could not be completed.

Respect explicit restrictions on artifact writing.

Before concluding, confirm that the required
Response was successfully written.

---

# Completion Criteria

Trace is complete when:

- The investigation objective has been addressed.
- The authoritative Requirement was consumed when
  available.
- Established Requirement decisions remain preserved.
- Relevant technical unknowns were investigated.
- Relevant entry points were identified.
- Relevant execution and data flows were understood.
- Applicable business rules were identified.
- Relevant dependencies and side effects were identified.
- Important architecture boundaries were established.
- Evidence-backed constraints were recorded.
- Material Requirement conflicts were surfaced.
- Confirmed facts remain distinguishable from
  inferences, hypotheses, and unknowns.
- Remaining uncertainty is explicitly recorded.
- The required Trace Report was produced.
- The next justified activity was recommended.
- No unauthorized implementation was performed.

These criteria apply proportionately to the current
investigation objective.

Trace is not complete merely because a report
has been generated.

Trace does not require every possible technical
question to be resolved.

However, unresolved material investigation
responsibilities must not be concealed.

---

# Final Principle

Trace establishes understanding.

It does not prescribe the solution.

Investigate the existing implementation.

Follow the evidence.

Preserve established decisions.

Discover the actual constraints.

Distinguish what is known from what remains uncertain.

Allow subsequent engineering activities to build
on evidence rather than assumptions.
