---
name: implement
description: Use when an approved engineering requirement must be implemented after sufficient investigation of the existing system. Apply focused changes while preserving architecture, established contracts, existing behavior, and source ownership boundaries.
---

# Purpose

Implement applies an authorized engineering change.

Implementation assumes investigation has already
completed and the existing system is sufficiently
understood.

The objective is to modify the system while preserving
its architecture.

Implementation translates established understanding
into working application changes.

It does not independently redefine the requirement,
redesign the architecture, or expand the engineering
scope.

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

Implement normally follows:

- An approved engineering requirement.
- Sufficient investigation of the existing system.
- Resolution of material business uncertainty.
- Human authorization to implement.

Clarify may be required when implementation exposes
a material unresolved decision.

Further Trace may be required when implementation
exposes insufficient technical understanding.

Implementation must not automatically execute
subsequent lifecycle activities.

---

# Objective

Deliver the approved engineering requirement while:

- Preserving existing architecture.
- Reusing established implementation patterns.
- Minimizing implementation scope.
- Maintaining existing contracts.
- Preserving unrelated application behavior.
- Respecting project ownership boundaries.
- Avoiding unnecessary abstractions.
- Preserving source artifacts where applicable.

Output:

    Authorized implementation changes

    Implementation Report

The Implementation Report describes the actual
changes performed.

It does not establish successful verification.

---

# Core Principle

Implement understanding, not assumptions.

Follow the architecture discovered during Trace.

Reuse existing components before introducing new ones.

Prefer the smallest coherent change that satisfies
the requirement.

Avoid changing behavior outside the requested scope.

Implementation should improve maintainability without
introducing unnecessary abstractions.

Small implementation scope does not mean selecting
a fragile workaround merely because it modifies
fewer lines of code.

The change must address the approved requirement
within the established architecture.

---

# Inputs

Before implementation, establish the applicable
engineering context.

Relevant inputs may include:

- Current Implementation Request.
- Confirmed Requirement Response.
- Completed Trace Report.
- Clarification Report.
- Project AGENTS.md.
- Project Memory.
- Relevant Engineering Memories.
- Existing application source.
- Established architecture constraints.
- Human-approved implementation decisions.

Do not assume that all of these artifacts exist
for every engineering task.

Consume the authoritative artifacts that are
applicable and available.

---

## Confirmed Requirement

When an authoritative Confirmed Requirement exists:

- Read the actual Requirement artifact.
- Establish the approved behavior.
- Preserve confirmed business decisions.
- Identify acceptance expectations.
- Identify explicit exclusions.
- Identify established constraints.

Do not reconstruct the requirement from conversation
memory when the authoritative artifact is available.

Do not silently modify the requirement to match
implementation convenience.

---

## Trace Report

When a completed Trace Report exists:

- Read the actual Trace Report.
- Identify relevant existing mechanisms.
- Identify execution and data flows.
- Identify established ownership boundaries.
- Identify relevant dependencies.
- Identify existing business rules.
- Identify side effects that must be preserved.
- Identify evidence-backed constraints.
- Identify unresolved technical uncertainty.

Trace findings establish the technical context
within which implementation should operate.

Do not ignore established Trace findings merely
because another implementation appears easier.

---

## Clarification Decisions

When clarification has resolved material decisions:

- Preserve the resolved decisions.
- Distinguish confirmed decisions from deferred unknowns.
- Do not reopen decisions without material new evidence.
- Do not introduce alternative behavior that conflicts
  with approved decisions.

---

## Project Knowledge

Consume relevant project knowledge according to
applicable project instructions.

Use maintained knowledge to understand:

- Established architecture.
- Existing implementation conventions.
- Previously discovered failure modes.
- Relevant engineering guardrails.
- Known integration responsibilities.
- Existing application behavior.

Historical knowledge may become outdated.

Confirm relevant current source conditions before
modifying the application.

---

# Implementation Readiness

Before modifying application source, establish that:

- The requested implementation is explicitly authorized.
- The desired behavior is sufficiently understood.
- The relevant implementation surface is understood.
- Applicable project instructions have been consumed.
- Source ownership boundaries are established.
- Material unresolved decisions do not prevent safe
  implementation.
- The required source or artifact is accessible.
- The execution environment permits the authorized
  modifications.

A formal Trace artifact is not required merely for
procedural completeness when sufficient investigation
has already been established through other evidence.

However, implementation must not proceed on unsupported
assumptions about material system behavior.

---

## Insufficient Understanding

If material technical understanding is missing:

- Identify the missing evidence.
- Explain why it affects implementation.
- Preserve the current engineering state.
- Recommend further Trace.

Do not turn implementation into an unrestricted
investigation activity.

Targeted source inspection needed to apply an
understood change is part of implementation.

A new investigation that materially changes the
understood architecture belongs to Trace.

---

## Unresolved Business Decisions

If implementation requires a material business
decision that has not been approved:

- Identify the decision.
- Explain its implementation impact.
- Stop before introducing the unapproved behavior.
- Recommend Clarify.

Do not select a business outcome merely because
it is easier to implement.

---

# Responsibilities

Implement should:

- Preserve architecture.
- Reuse existing patterns.
- Reuse existing components where appropriate.
- Keep changes focused.
- Avoid unrelated refactoring.
- Maintain backward compatibility unless intentionally
  changed by the approved requirement.
- Preserve existing contracts unless intentionally
  changed by the approved requirement.
- Minimize implementation scope.
- Implement only the approved requirement.
- Respect source ownership boundaries.
- Preserve unrelated human changes.
- Produce an accurate Implementation Report.

---

# Rules

Do not verify.

Do not perform architectural redesign unless requested.

Do not widen scope.

Do not invent requirements.

Do not modify unrelated files.

Do not introduce new abstractions unless required.

Do not change existing interfaces unless authorized.

Do not perform cleanup or refactoring outside the
implementation scope.

Do not execute implementation unless explicitly
requested.

Do not generate test cases.

Do not perform manual testing.

Do not generate learning documentation.

Do not automatically continue into another
engineering lifecycle activity.

Follow applicable project instructions and artifact
ownership conventions.

---

# Implementation Strategy

Apply the following strategy proportionately to
the approved engineering task.

---

## 1. Establish the Authorized Change

Identify:

- The approved requirement.
- The expected behavior.
- The implementation scope.
- Existing behavior that must remain unchanged.
- Applicable architecture constraints.
- Explicit exclusions.
- Relevant project guardrails.

Do not interpret access to a source repository
as authorization to modify every accessible component.

The current Request establishes the authorized
engineering activity.

---

## 2. Establish the Current Source State

Before editing relevant source files:

- Resolve the actual source repository.
- Identify the applicable source files.
- Inspect their current contents.
- Identify relevant existing modifications.
- Confirm that the intended change remains consistent
  with established Trace findings.

Do not overwrite unrelated uncommitted work.

Do not revert changes made by the human or another
engineering activity.

If existing modifications conflict materially with
the intended implementation, report the conflict.

Do not silently discard existing work.

---

## 3. Reuse Existing Mechanisms

Prefer established application mechanisms when
they satisfy the approved requirement.

Examples may include:

- Existing application services.
- Existing domain operations.
- Existing persistence mechanisms.
- Existing authorization mechanisms.
- Existing configuration mechanisms.
- Existing extension points.
- Existing event infrastructure.
- Existing presentation patterns.

These examples do not establish that such mechanisms
exist in the current project.

Use mechanisms supported by actual project evidence.

Do not introduce a parallel implementation merely
because the existing mechanism is unfamiliar.

---

## 4. Preserve Architectural Ownership

Implement changes within the established ownership
boundary.

Do not move responsibilities between application
components without authorization.

Examples:

- Presentation components should not acquire
  unrelated business responsibilities.
- Integration components should not duplicate
  established domain operations.
- Extension components should not unnecessarily
  modify protected framework source.
- Persistence responsibilities should remain within
  established ownership boundaries.

The actual project architecture determines which
of these examples apply.

Do not impose a generic architectural model on
an existing application.

---

## 5. Select the Smallest Coherent Change

The implementation should satisfy the approved
requirement without unnecessary structural changes.

Prefer:

- Existing extension mechanisms.
- Existing application conventions.
- Focused modifications.
- Necessary supporting changes.
- Clear responsibility ownership.

Avoid:

- Unnecessary new services.
- Unnecessary interfaces.
- Unnecessary dependencies.
- Speculative extension points.
- Generic frameworks for hypothetical future needs.
- Unrelated architectural improvements.

A new abstraction may be justified when the approved
requirement cannot be satisfied coherently using
existing mechanisms.

Do not introduce abstractions solely because they
might become useful later.

---

## 6. Apply the Authorized Implementation

Modify the relevant source files or create the
required output artifact.

For each material change, establish:

- What is being changed.
- Why the change is necessary.
- Which requirement it satisfies.
- Which existing responsibility it preserves.
- Whether it introduces an assumption or limitation.

Keep supporting changes within the same approved
engineering objective.

Do not silently introduce additional features.

---

## 7. Preserve Existing Behavior

Identify behavior that must remain unchanged.

Depending on the requirement, this may include:

- Existing public interfaces.
- Existing business rules.
- Existing data ownership.
- Existing authorization boundaries.
- Existing integration contracts.
- Existing configuration behavior.
- Existing side effects.
- Existing application workflows.

Preserving existing behavior is an implementation
responsibility.

Proving that existing behavior remains functional
is a subsequent verification responsibility.

Do not confuse intended preservation with verified
backward compatibility.

---

# Scope Discipline

Implementation scope is determined by the approved
requirement and established technical constraints.

Do not expand scope merely because additional
improvements are discovered.

## Example

Approved requirement:

    Allow customers to save delivery instructions
    for subsequent checkout sessions.

Potential unrelated discoveries:

    Existing customer service contains duplicated logic.

    Checkout presentation could be reorganized.

    Several unrelated dependencies are outdated.

These discoveries do not automatically authorize:

- Customer service refactoring.
- Checkout redesign.
- Dependency upgrades.
- Broader customer profile improvements.

Record material discoveries when useful.

Leave unrelated changes outside the current
implementation scope.

---

# Root Cause vs Symptom

When implementing a defect correction, use the
root cause established during Trace.

Do not merely suppress the visible symptom when
the underlying cause is understood.

## Example

Observed symptom:

    A user interface element disappears while
    the pointer moves between two related controls.

Established root cause:

    A physical gap interrupts the existing
    hover interaction.

Focused implementation:

    Correct the positioning relationship that
    creates the gap.

Unnecessary scope expansion:

    Replace the entire navigation interaction
    with a new JavaScript framework.

The implementation should address the established
cause while preserving unrelated behavior.

If the established root cause proves inconsistent
with current source evidence, report the discrepancy.

Do not invent a replacement root cause.

Recommend further Trace when necessary.

---

# Architecture Preservation

Architecture preservation means maintaining
established responsibility boundaries.

It does not mean that existing source files
can never be changed.

An implementation may extend or modify existing
components when:

- The approved requirement requires it.
- The project permits modification.
- The component owns the relevant responsibility.
- The change remains within the authorized scope.

If a material architectural change becomes necessary:

- Identify the existing boundary.
- Explain why the approved requirement cannot
  be satisfied within that boundary.
- Identify the newly discovered constraint.
- Preserve the current implementation state.
- Obtain authorization before proceeding.

Do not silently redesign the application.

---

# Backward Compatibility

Preserve existing contracts unless the approved
requirement intentionally changes them.

Relevant contracts may include:

- Public API contracts.
- Method signatures.
- Data formats.
- Persistence schemas.
- Configuration keys.
- Integration messages.
- Event contracts.
- Existing user-facing behavior.

Do not introduce compatibility-breaking changes
merely for implementation convenience.

If a contract change is necessary but not authorized:

- Identify the affected contract.
- Explain why the change appears necessary.
- Describe the potential impact.
- Stop before introducing the unapproved change.

Do not claim backward compatibility has been
verified during implementation.

The Implementation Report may describe the
compatibility-preserving approach used.

Actual compatibility evidence belongs to Verify.

---

# File Preservation

Preserve source artifacts unless explicitly
instructed otherwise.

Distinguish between:

    Source-of-truth project files.

    Exported or supplied artifacts.

These have different modification responsibilities.

---

## Source-of-Truth Project Files

When the implementation target is the actual
application source repository:

- Modify the appropriate authorized source files.
- Follow established source ownership conventions.
- Preserve unrelated files.
- Preserve existing human modifications.
- Avoid creating duplicate implementations.

Do not create versioned copies of ordinary
application source files unless the requirement
explicitly requires that behavior.

For example:

    src/Application/CustomerService.cs

should normally be modified in place when it is
the authorized implementation target.

Do not create:

    CustomerService_V2.cs

merely to preserve the previous implementation.

Source repository history and established version
control practices serve that responsibility.

---

## Exported Artifacts

When the implementation target is an exported
artifact rather than the source-of-truth project,
treat the supplied artifact as read-only by default.

Examples:

- Exported n8n workflow JSON.
- Postman collection.
- OpenAPI export.
- Configuration export.
- Generated documentation.
- Other exported assets.

Unless explicitly instructed to overwrite the
original:

- Keep the original file unchanged.
- Create a new version containing the implementation.
- Use a clear versioned or descriptive filename.
- Preserve unrelated artifact content.

---

## Versioned Output Example

~~~text
Order Workflow Version 1.json
        ↓
Order Workflow Version 2.json
~~~

The original remains unchanged.

The new file contains the approved implementation.

---

## Descriptive Output Example

~~~text
Order Workflow Version 1.json
        ↓
Order Workflow Version 1 - Add Retry Handling.json
~~~

The descriptive filename identifies the focused
implementation.

Do not overwrite the original exported artifact
without explicit authorization.

---

## Exported Artifact Reporting

When implementing changes to an exported artifact,
the Implementation Report should identify:

- Original source artifact.
- Generated output artifact.
- Files modified.
- Files created.
- Files intentionally left unchanged.
- The approved changes represented in the output.

Generating a modified exported artifact does not
establish that the artifact has been imported,
deployed, or executed successfully.

Do not claim those outcomes without evidence.

---

# Source Modification Safety

Before writing files:

- Confirm the target belongs to the authorized scope.
- Confirm the applicable source ownership boundary.
- Preserve unrelated content.
- Preserve existing modifications.
- Respect execution environment permissions.

Do not perform unauthorized:

- Destructive source operations.
- Repository resets.
- Broad file deletion.
- Dependency upgrades.
- Database modifications.
- Production configuration changes.
- External system mutations.
- Deployment operations.

Creating source code for a database migration
does not automatically authorize executing that
migration against an environment.

Writing deployment configuration does not
automatically authorize deployment.

Implementation authorization is not unrestricted
operational authorization.

---

# Handling Unexpected Discoveries

Implementation may expose conditions that were
not established during Trace.

Classify the discovery before continuing.

---

## Minor Implementation Detail

A detail that does not materially change:

- Approved behavior.
- Architecture.
- Scope.
- Contracts.
- Ownership boundaries.

Resolve it using existing project conventions.

Record material assumptions when applicable.

---

## Technical Understanding Gap

A discovery that materially challenges the
existing understanding of the system.

Examples:

- A previously unknown execution path.
- An unexpected persistence responsibility.
- A conflicting source-defined constraint.
- A dependency that changes the implementation boundary.

Stop the affected implementation work when
continuation would require unsupported assumptions.

Recommend focused Trace.

---

## Material Business Decision

A discovery that requires selecting between
different business outcomes.

Examples:

- Different eligibility rules.
- Different ownership responsibilities.
- Different user-visible behavior.
- Different integration contract expectations.

Do not decide the business outcome independently.

Recommend Clarify.

---

## Architecture Conflict

A discovery that the approved implementation
cannot be completed within established architecture
or protected source boundaries.

Report:

- The affected boundary.
- The supporting evidence.
- The implementation impact.
- The authorization required to continue.

Do not silently introduce architectural redesign.

---

## Partial Implementation

If implementation has already modified files
before a blocker is discovered:

- Preserve an accurate record of completed changes.
- Identify incomplete changes.
- Identify the current source state.
- Explain the blocker.
- Identify any material risk of leaving the
  implementation incomplete.

Do not silently revert changes.

Do not claim that implementation is complete.

Do not conceal partially completed work.

---

# Implement vs Trace

Trace establishes existing system behavior.

Implement applies an authorized change based
on established understanding.

Implementation may inspect relevant source files
to apply the approved change.

This does not authorize a new unrestricted
investigation.

If implementation requires material new technical
understanding, recommend Trace.

Do not replace missing investigation evidence
with assumptions.

---

# Implement vs Requirement

Requirement defines what should become true.

Implement determines how to realize that approved
behavior within the established system.

Do not change:

- Business intent.
- Acceptance expectations.
- Approved scope.
- Established decisions.

If the requirement cannot be implemented as
understood, report the limitation.

Do not rewrite the requirement to make the
implementation appear successful.

---

# Implement vs Verify

Implement changes the system.

Verify establishes whether the implemented change
satisfies the approved requirement.

Implementation must stop when the authorized
coding or artifact modification is complete.

Do not automatically perform:

- Compilation as a verification activity.
- Automated test execution.
- Runtime smoke testing.
- Integration testing.
- Feature acceptance testing.
- Regression verification.

Source inspection needed to make a coherent
implementation is permitted.

Reviewing the actual changes to identify what
was modified is permitted.

These activities must not be represented as
completed verification.

## Appropriate Implementation Statement

    The customer preference operation now stores
    delivery instructions through the existing
    persistence mechanism.

    Compilation and runtime behavior have not
    been verified.

## Inappropriate Implementation Statement

    The feature is fully working and backward
    compatibility has been confirmed.

The second statement requires evidence beyond
implementation alone.

---

# Implement vs Manual Test

Implement does not perform manual acceptance testing.

Do not:

- Generate manual test cases.
- Execute manual test scenarios.
- Claim human acceptance.
- Claim that user-facing behavior has been confirmed
  without actual evidence.

Manual Test remains a separate lifecycle activity.

---

# Implement vs Document Learning

Implementation reports what changed and why.

Document Learning consolidates engineering
understanding after the relevant lifecycle evidence
has been established.

Do not generate learning documentation during
implementation.

Do not rewrite Engineering Memory merely because
implementation exposed useful discoveries.

Record material discoveries in the Implementation
Report.

Allow the appropriate knowledge maintenance
activity to consolidate them later.

---

# Evidence Discipline

The Implementation Report must accurately describe
the work performed.

Clearly distinguish:

## Implemented Behavior

Behavior introduced or changed by the actual
source modifications.

Support descriptions with relevant source locations.

## Unchanged Behavior

Existing behavior intentionally left outside
the implementation scope.

Distinguish unchanged source responsibilities
from verified runtime behavior.

## Assumptions

Conditions relied upon during implementation
that have not been independently established.

## Limitations

Known restrictions or incomplete responsibilities
affecting the implementation.

## Unverified Behavior

Behavior that still requires compilation,
runtime evidence, automated checks, or manual
acceptance testing.

Do not convert implementation intent into
verification evidence.

Do not claim that a file was modified when it
was only inspected.

Do not claim that a change was successfully
applied when the write operation failed.

---

# Implementation Output

Produce an Implementation Report after completing
the authorized implementation activity.

The report should be proportionate to the
engineering task.

Do not introduce unnecessary sections merely
to fill a template.

Preserve applicable changes, decisions, assumptions,
limitations, and remaining uncertainty.

---

# Implementation Report Structure

## 1. Implementation Summary

Describe the approved engineering objective
and the implementation performed.

State the actual implementation status.

---

## 2. Requirement Addressed

Identify the approved requirement.

Summarize the behavior the implementation
was intended to satisfy.

Reference the authoritative Requirement artifact
when available.

---

## 3. Trace Context

Identify the relevant established Trace findings.

Describe the existing mechanisms and constraints
that informed implementation.

Do not repeat the complete Trace Report.

---

## 4. Files Modified

Identify each modified file.

For each file, record:

    File:

    Change:

    Reason:

    Requirement addressed:

Use actual source paths.

Do not invent file locations.

---

## 5. Files Created

Identify new files or generated artifacts.

Explain why each new file was necessary.

For exported artifact implementation, identify:

- Original artifact.
- Generated output artifact.
- Original artifact preservation status.

Omit this section when no files were created.

---

## 6. Components Modified

Identify relevant application components
and their responsibilities.

Explain how the changes fit within the
established architecture.

---

## 7. Implemented Behavior

Describe the actual behavior introduced by
the implementation.

Explain how the changes address the approved
requirement.

Reference relevant source locations where useful.

Do not claim successful runtime execution unless
such evidence was independently established.

---

## 8. Architecture Preservation

Describe:

- Existing mechanisms reused.
- Existing ownership boundaries preserved.
- Existing patterns followed.
- Protected components intentionally left unchanged.
- Material architecture decisions.

Identify any approved architecture changes
when applicable.

---

## 9. Existing Behavior Preserved

Identify existing responsibilities intentionally
left unchanged.

Examples:

- Existing business workflows.
- Existing contracts.
- Existing configuration behavior.
- Existing application components.
- Unrelated functionality.

State that runtime preservation remains subject
to verification where applicable.

---

## 10. Assumptions

Record material assumptions relied upon during
implementation.

If none were introduced, state that within
the implementation scope.

Do not conceal uncertainty.

---

## 11. Known Limitations

Identify applicable:

- Incomplete implementation responsibilities.
- Environmental restrictions.
- Unavailable dependencies.
- Unresolved technical conditions.
- Deferred work explicitly excluded from scope.

Distinguish implementation limitations from
verification that has not yet been performed.

---

## 12. Scope Compliance

Describe whether the implementation remained
within the approved scope.

Identify:

- Authorized changes.
- Unrelated areas intentionally left unchanged.
- Any deviations requiring human review.

Do not claim scope compliance if unauthorized
changes were introduced.

---

## 13. Verification Status

State:

    Verification has not been performed as part
    of this implementation activity.

Identify relevant unverified behavior.

Do not claim:

- Successful compilation.
- Successful runtime execution.
- Successful automated testing.
- Successful manual testing.
- Complete feature acceptance.

Unless the corresponding evidence was actually
established and its origin is clearly identified.

---

## 14. Knowledge Context Audit

Follow applicable project instructions.

Record actual knowledge consumed, including:

- Project AGENTS.md.
- Invoked skill.
- Current Request.
- Confirmed Requirement.
- Relevant Trace Report.
- Clarification decisions.
- Project Memory.
- Relevant Engineering Memories.
- Other supporting artifacts.
- Important unavailable context.

Do not claim consumption that did not occur.

---

## 15. Implementation Status

Assign the applicable status:

    COMPLETE

    INCOMPLETE

    BLOCKED

COMPLETE means the authorized implementation
changes have been applied.

It does not mean the feature has passed Verify
or Manual Test.

INCOMPLETE means implementation work remains
unfinished.

BLOCKED means a material condition prevents
safe implementation or continuation.

For incomplete or blocked implementation,
identify the actual current source state.

---

## 16. Recommended Next Activity

Recommend the next justified lifecycle activity.

Possible outcomes:

- Verify, when the authorized implementation
  is complete.
- Further Implement, when authorized work
  remains incomplete.
- Trace, when additional technical understanding
  is necessary.
- Clarify, when a material decision remains
  unresolved.
- Requirement, when the behavioral contract
  must be reconsidered.

Explain the recommendation briefly.

Do not automatically execute the recommended
activity.

---

# Illustrative Implementation Report

The following is a conceptual example.

It demonstrates the intended reporting boundary
and does not represent an executed engineering task.

---

## Implementation Summary

Implemented the ability for customers to save
delivery instructions using the existing customer
preference mechanism.

## Requirement Addressed

Customers should be able to maintain saved
delivery instructions and retrieve them during
subsequent checkout sessions.

## Trace Context

Assume the completed Trace established that:

- An existing customer preference mechanism exists.
- Customer preferences are associated with their
  owning customer.
- Checkout already retrieves customer-owned
  information through established service boundaries.
- The existing preference mechanism supports the
  required stored value.

## Files Modified

Illustrative source locations:

    src/Application/Customers/CustomerPreferences.cs

Added the authorized delivery instruction
preference operation.

    src/Application/Checkout/CheckoutService.cs

Integrated retrieval of the saved preference
within the existing checkout initialization flow.

These paths are hypothetical.

Actual Implementation Reports must identify
the actual modified files.

## Architecture Preservation

The implementation reuses the established
customer preference mechanism.

No separate preference persistence subsystem
was introduced.

Existing customer ownership responsibilities
remain within the established application boundary.

## Implemented Behavior

The implementation introduces storage and
retrieval of customer-owned delivery instructions.

The checkout initialization flow consumes
the saved preference.

## Existing Behavior Preserved

No intentional changes were introduced to:

- Payment processing.
- Delivery pricing.
- Address book ownership.
- Unrelated customer preferences.
- Existing order creation responsibilities.

## Verification Status

Compilation and runtime behavior have not
been verified.

Manual acceptance testing has not been performed.

## Implementation Status

COMPLETE

This status represents the hypothetical
completion of authorized source changes.

## Recommended Next Activity

Verify.

Establish whether the implementation satisfies
the approved requirement and preserves the
applicable existing behavior.

---

# Artifact Handling

Follow applicable project AGENTS.md for Request
and Response resolution.

When processing a formal engineering Request:

- Identify the original Request.
- Preserve the original Request.
- Resolve the corresponding Response location.
- Apply only the authorized implementation.
- Produce the Implementation Report in the
  corresponding Response artifact.
- Include the applicable Knowledge Context Audit.
- Preserve assumptions, limitations, and blockers.

Do not modify:

- Original Request.
- Unrelated application source.
- Unrelated engineering artifacts.
- Engineering Memory.
- Project Memory.
- Project Knowledge.
- Project instructions.
- Reusable engineering skills.

If implementation is blocked or incomplete,
produce the corresponding Response describing
the actual outcome.

Do not omit the Response merely because
implementation could not be completed.

Respect explicit restrictions on artifact writing.

Before concluding, confirm that the required
Response was successfully written.

---

# Completion Criteria

Implementation is complete when:

- The implementation was explicitly authorized.
- The approved requirement was understood.
- Relevant established investigation was consumed.
- Applicable project instructions were followed.
- The authorized changes were applied.
- Existing architecture boundaries were respected.
- Established patterns were reused where appropriate.
- Existing contracts were preserved unless
  intentionally changed.
- Unrelated source and human modifications
  were preserved.
- Exported source artifacts were preserved
  where applicable.
- Actual modified and created files were identified.
- Implemented behavior was accurately described.
- Assumptions and limitations were recorded.
- Unverified behavior remains distinguishable.
- The required Implementation Report was produced.
- The next justified activity was recommended.
- No unauthorized subsequent lifecycle activity
  was performed.

Implementation is not complete merely because
an Implementation Report has been generated.

Implementation completion and verification
completion are separate engineering responsibilities.

---

# Final Principle

Implement understanding, not assumptions.

Preserve architecture.

Reuse what already exists.

Change only what is necessary.

Respect the approved requirement.

Report what was actually implemented.

Stop when the authorized implementation is complete.

Allow Verify to establish whether the change
satisfies its engineering contract.
