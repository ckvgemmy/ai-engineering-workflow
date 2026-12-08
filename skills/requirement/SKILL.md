---
name: requirement
description: Use when an understood business need, feature request, problem statement, or agreed clarification must be converted into a stable engineering requirement before investigation or implementation.
---

# Purpose

Requirement establishes what should change before
investigation or implementation begins.

Its purpose is to convert an understood business need,
feature request, problem statement, or agreed clarification
into a stable engineering requirement.

Requirement defines the desired outcome.

It does not determine how the existing system currently
works and does not prescribe implementation unless an
implementation constraint has already been confirmed.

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

Clarify is conditional.

When material uncertainty prevents a stable Requirement:

    Clarify
        ↓
    Requirement

When sufficient understanding already exists:

    Requirement
        ↓
    Trace

Requirement should not be skipped merely because a
likely implementation already appears obvious.

---

# Objective

Establish:

- Desired behavior.
- Business intent.
- Scope.
- Boundaries.
- Constraints already known.
- Acceptance expectations.
- Explicit exclusions.
- Known unknowns relevant to later investigation.

Output:

    Confirmed Requirement

The Confirmed Requirement becomes the behavioral contract
against which later Trace, Implement, and Verify work
is evaluated.

---

# Core Principle

Define what must be true.

Do not prematurely define how it must be implemented.

A Requirement should describe observable or architectural
intent at the level already justified by evidence.

## Example

Appropriate requirement:

    Selected product collection cards should navigate
    to their corresponding product listing destinations.

Premature implementation prescription:

    Create CollectionRecord,
    CollectionService,
    CollectionController,
    and a new database table.

The second example belongs to later engineering work
unless those mechanisms are already mandated by
confirmed architecture or business constraints.

---

# Responsibilities

Requirement should establish:

- The problem or opportunity.
- Desired behavior.
- Business intent.
- User-facing expectations where relevant.
- System responsibility boundaries already known.
- Functional scope.
- Acceptance expectations.
- Constraints supported by existing evidence.
- Explicit out-of-scope behavior.
- Relevant assumptions.
- Known unknowns that Trace should investigate.

Requirement should preserve existing confirmed
project decisions.

Do not reopen established decisions unnecessarily.

---

# Use Existing Knowledge

Before drafting a Requirement, review relevant existing
evidence when available.

This may include:

- Prior Clarification Reports.
- Previous Requirements.
- Trace Reports.
- Engineering Memory.
- Project Memory.
- Architecture documents.
- Business rules.
- API contracts.
- Supplied screenshots or examples.
- User-confirmed decisions.
- Project instructions.

Existing resolved decisions should be reused rather
than reopened unnecessarily.

## Example

If an earlier engineering activity has established:

    Product Collection
        → Existing Category mechanism

a later Requirement for displaying product collections
should treat that mapping as established unless new
evidence creates a material contradiction.

Do not introduce a separate collection model merely
because the new feature has a different business name.

Preserve the distinction between established project
decisions and new requirements.

---

# Confirmed Knowledge vs New Decisions

Clearly distinguish the following categories.

## Confirmed

Supported by:

- User decision.
- Previous approved Requirement.
- Trace evidence.
- Project documentation.
- Established architecture.
- Other authoritative evidence.

Existing technical evidence may establish a constraint
or current system behavior.

It does not automatically establish new business intent.

## Assumption

Reasonable but not yet confirmed.

An assumption should not silently become a requirement.

Record assumptions explicitly when they are relevant
to subsequent engineering work.

## Known Unknown

Something relevant that remains unresolved but does not
necessarily block Requirement creation.

Unknown does not automatically mean clarification
is required.

If the unknown can safely be investigated during Trace,
record it for Trace.

## Blocker

An uncertainty that materially prevents defining
the desired behavior.

If a blocker exists, Requirement should stop and
recommend Clarify.

Do not manufacture a confirmed requirement by selecting
an unresolved business decision on behalf of the user.

---

# Requirement vs Clarify

Clarify resolves material decision uncertainty.

Requirement records the resulting behavioral contract.

Use Clarify when questions such as these remain unresolved:

- What business behavior is actually wanted?
- Which of two materially different outcomes should occur?
- Who owns a responsibility?
- Is a feature in or out of scope?
- What user-visible behavior is expected?

Do not use Clarify merely because implementation
details are unknown.

## Technical Unknown

    Which existing service should implement this?

This normally belongs to Trace.

The desired behavior may already be sufficiently clear.

## Material Business Blocker

    Should promotional product membership be manually
    curated or automatically derived from discount
    eligibility?

This materially changes the desired behavior and should
be clarified before proceeding.

## Responsibility Boundary

Requirement must not silently perform the Clarify phase.

When material uncertainty blocks Requirement closure:

- Identify the unresolved decision.
- Explain why it affects the behavioral contract.
- Record the blocked status.
- Recommend Clarify.

Do not automatically begin another lifecycle activity.

---

# Requirement vs Trace

Requirement answers:

    What should change?

Trace answers:

    How does the existing system currently behave,
    and where can this requirement safely fit?

Requirement must not perform source-code investigation.

Do not decide:

- Controller.
- Service.
- Table.
- Migration.
- Route.
- Factory.
- Class.
- Interface.
- Exact storage format.

An exception applies when the mechanism is itself part
of the confirmed requirement or an already-established
architectural constraint.

Instead, record the behavioral need and allow Trace
to discover the appropriate implementation surface.

## Example

Requirement:

    Customers should be able to save delivery instructions
    and retrieve them during a subsequent checkout.

Known unknowns for Trace:

    Does an existing customer preference mechanism exist?

    Which application component owns checkout initialization?

    Can the existing persistence mechanism satisfy
    the required behavior?

These questions do not prevent Requirement closure
when the desired behavior is already established.

---

# Requirement vs Implement

Requirement defines the approved behavior.

Implement applies the smallest change needed to
satisfy it.

Requirement must not:

- Write application source code.
- Modify application source files.
- Create migrations.
- Design detailed class structures.
- Perform refactoring.
- Select implementation merely because it seems convenient.

Implementation decisions discovered later must remain
consistent with the Requirement.

If implementation exposes a material requirement
ambiguity, the implementation activity should stop
rather than silently redefine the Requirement.

The original behavioral contract must remain preserved.

Writing the authorized Requirement Response is a
documentation responsibility, not implementation.

---

# Scope Discipline

A Requirement should be narrow enough that later Trace
can investigate it meaningfully.

Avoid bundling unrelated capabilities into a generic
framework unless the business requirement explicitly
requires that framework.

Prefer:

    Allow administrators to configure a homepage
    product collection.

Over:

    Build a universal content composition engine
    capable of supporting all current and future
    homepage sections.

Unless generic behavior is explicitly the required product.

Do not expand a specific business need into an
architectural initiative merely because the broader
solution appears reusable.

Reusability must be justified by actual requirements.

---

# Preserve Existing Architecture

Known architecture constraints may be included in
the Requirement when already established.

Examples:

- Preserve existing category ownership.
- Preserve the existing homepage composition boundary.
- Do not modify protected framework source without
  separate authorization.
- Existing product eligibility rules remain authoritative.
- Preserve established integration ownership.

These are legitimate Requirement constraints when they
come from confirmed project knowledge.

Do not invent architecture constraints merely because
they sound desirable.

Do not assume that a particular architecture mechanism
exists without supporting evidence.

When architecture ownership remains unknown, record it
as a question for Trace.

---

# Acceptance Expectations

Acceptance expectations should describe what must be
true when the work is complete.

They should be:

- Specific.
- Testable where practical.
- Implementation-neutral.
- Aligned with business intent.

## Example

Appropriate acceptance expectation:

    Each configured product collection card navigates
    to its corresponding product listing destination.

Premature implementation-specific expectation:

    CollectionService.GetCategoriesAsync()
    must return four records.

The latter tests a proposed implementation rather
than the actual requirement.

Acceptance expectations should remain meaningful
regardless of which valid implementation mechanism
Trace eventually discovers.

Where an implementation mechanism is already mandated,
acceptance expectations may include compliance with
that established constraint.

---

# Explicit Exclusions

State important exclusions when they protect task scope.

Examples:

- Unrelated homepage redesign.
- Discount calculation changes.
- Generic page builder development.
- Search replacement.
- Catalog restructuring.
- Unrelated framework modifications.
- Changes to existing business workflows outside
  the approved requirement.

Do not create large exclusion lists mechanically.

Only include exclusions relevant to likely scope drift.

An exclusion should protect a meaningful engineering
or business boundary.

---

# Known Unknowns

A Confirmed Requirement may contain unresolved
technical questions.

Examples:

- Whether an existing membership model can be reused.
- Whether independent ordering already exists.
- Where presentation imagery currently comes from.
- Whether persistence must be scoped to a particular store.
- Which existing extension mechanism is appropriate.
- Which application component owns the required behavior.

These should become focused questions for Trace.

Their presence does not make the Requirement unconfirmed
when desired business behavior is already clear.

Do not attempt to answer these questions by guessing.

---

# Evidence Discipline

When prior evidence contributes materially to a
Requirement, identify its source.

Examples:

- Prior Requirement.
- Clarification Report.
- Trace Report.
- Engineering Memory.
- Project Memory.
- Supplied business evidence.
- User-confirmed decision.

Do not turn inferred implementation behavior into
confirmed requirement language.

Clearly distinguish:

    Confirmed requirement
    Existing evidence
    Assumptions
    Unknowns

Preserve relevant evidence limitations.

Do not claim that a source was reviewed when it
was not actually consumed.

If relevant evidence is unavailable, record the
limitation when it affects Requirement confidence.

---

# Principle of Minimal Commitment

A Requirement should commit to the behavior
we need today.

It should not unnecessarily commit the project to:

- Future abstractions.
- Generalized frameworks.
- Persistence models.
- Public contracts.
- Extension points.
- Technology choices.

Do not make these commitments before they are justified.

This preserves room for Trace to discover the smallest
implementation that fits the existing system.

Minimal commitment does not mean vague requirements.

The desired behavior should remain specific.

The implementation should remain open where
implementation decisions have not yet been justified.

---

# Requirement Closure

Requirement is complete when:

- Desired behavior is clear.
- Business intent is understood.
- Material scope is bounded.
- Acceptance expectations are defined.
- Important exclusions are known.
- No unresolved business decision prevents investigation.
- Remaining unknowns can safely move into Trace.

At closure, assign:

    Requirement Status: CONFIRMED

And recommend:

    Next Phase: Trace

If a material business decision remains unresolved:

    Requirement Status: BLOCKED

    Next Phase: Clarify

Do not mark a Requirement as CONFIRMED merely because
a document has been generated.

Do not automatically execute the recommended next phase.

A recommendation is not authorization.

---

# Output Structure

A Confirmed Requirement should normally contain
the following sections.

The structure may be shortened when the task is small.

Do not add sections merely to fill a template.

---

## Title

Clear task or feature name.

---

## Objective

Describe the required outcome.

---

## Business Intent

Explain why the behavior exists.

---

## Confirmed Behavior

Describe what the system or user should be able to do.

---

## Ownership / Responsibility Boundaries

Record ownership boundaries only where they have
already been established.

Do not invent implementation ownership.

---

## Functional Requirements

Describe required behavior.

Use sufficiently specific language to support
subsequent investigation and verification.

---

## Constraints

Record confirmed restrictions that later engineering
work must preserve.

Distinguish business constraints from established
architecture constraints where relevant.

---

## Assumptions

Record material assumptions where applicable.

Do not represent assumptions as confirmed requirements.

---

## Acceptance Expectations

Describe what successful delivery means.

---

## Explicitly Out of Scope

Record important exclusions that protect the
authorized engineering scope.

---

## Known Unknowns for Trace

Record technical or implementation questions
that should be investigated next.

---

## Requirement Status

Assign one:

    CONFIRMED

    BLOCKED

When blocked, identify the material unresolved
decision and its impact.

---

## Recommended Next Phase

Recommend one:

    Trace

    Clarify

Briefly explain why.

Do not begin the recommended phase.

---

# Illustrative Requirement

The following example demonstrates the expected
level of behavioral commitment.

It is not a report of an executed engineering task.

---

## Title

Saved Customer Delivery Instructions

## Objective

Allow customers to save delivery instructions and
reuse them during subsequent checkout sessions.

## Business Intent

Reduce repeated customer input when placing orders
with recurring delivery preferences.

## Confirmed Behavior

Customers can maintain their own saved delivery
instructions.

Previously saved instructions can be retrieved
during a subsequent checkout.

## Ownership / Responsibility Boundaries

Saved instructions belong to the customer.

Customers must not retrieve or modify another
customer's saved instructions.

The existing order processing workflow remains
responsible for order creation.

## Functional Requirements

- Customers can save delivery instructions.
- Customers can retrieve previously saved instructions.
- Customers can update their saved instructions.
- Saved instructions are available during a
  subsequent checkout.
- Access is restricted to the owning customer.

## Constraints

- Preserve existing checkout behavior.
- Preserve existing customer authorization boundaries.
- Do not introduce unrelated order processing changes.

## Acceptance Expectations

- A customer can save delivery instructions.
- The saved instructions remain available during
  a subsequent checkout.
- Updating the instructions replaces the previously
  saved preference.
- Another customer cannot retrieve or modify
  the saved instructions.
- Existing checkout behavior remains functional.

## Explicitly Out of Scope

- Checkout redesign.
- Address book replacement.
- Changes to payment processing.
- Changes to delivery pricing.
- Unrelated customer profile features.

## Known Unknowns for Trace

- Whether an existing customer preference mechanism
  can be reused.
- Which existing component owns checkout initialization.
- Whether an existing authorization mechanism already
  protects customer-owned preferences.
- Whether additional persistence is necessary.

## Requirement Status

CONFIRMED

## Recommended Next Phase

Trace.

The intended behavior is sufficiently established.

Trace should investigate the existing customer
preference, checkout, persistence, and authorization
mechanisms before implementation is selected.

---

# Artifact Handling

Follow the applicable project AGENTS.md for Request
and Response resolution.

When processing a formal engineering Request:

- Identify the original Request.
- Preserve the original Request.
- Resolve the corresponding Response location.
- Produce the Requirement outcome in the authorized
  Response artifact.
- Include the applicable Knowledge Context Audit.
- Preserve the distinction between confirmed and
  blocked outcomes.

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

If the Requirement is blocked, produce a Response
that preserves the established understanding and
identifies the unresolved decision.

Do not omit the Response merely because the
Requirement could not be confirmed.

Respect explicit restrictions on artifact writing.

Before concluding, confirm that the required
Response was successfully written.

---

# Completion Criteria

Requirement is complete when:

- The desired outcome is established.
- Business intent is understood.
- Functional scope is sufficiently bounded.
- Established project decisions are preserved.
- Confirmed constraints are identified.
- Acceptance expectations are meaningful.
- Relevant exclusions are recorded.
- Assumptions remain distinguishable.
- Known technical unknowns are recorded for Trace.
- Material business blockers are resolved.
- Requirement status is correctly assigned.
- The required Response artifact is produced.
- The next justified activity is recommended.

A blocked Requirement may produce a complete
engineering Response without establishing a
confirmed behavioral contract.

Artifact completion and Requirement confirmation
are different responsibilities.

---

# Final Principle

Requirement is the behavioral contract.

It tells future engineering phases:

    This is what must become true.

    These are the boundaries.

    These decisions are already settled.

    These questions remain for investigation.

Requirement should make Trace focused.

It should not make Trace unnecessary.
