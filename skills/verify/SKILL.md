---
name: verify
description: Use when an implemented engineering change must be independently evaluated against its approved requirement. Gather static evidence first and progressively acquire stronger evidence only when it materially reduces an important confidence gap.
---

# Purpose

Verify independently evaluates whether an implementation
satisfies its approved engineering requirement.

Treat the implementation as if it were written by
another engineer.

Assume nothing.

Challenge everything.

The objective is not to confirm that the implementation
looks reasonable.

The objective is to seek evidence that can prove or
disprove whether the approved requirement was
implemented correctly.

Verification is static-first.

Execution is selective, targeted, and proportional
to the change.

Prefer the smallest deterministic check that can
prove the property under investigation.

Anything that remains unproven after justified
verification must be surfaced explicitly as a
confidence gap.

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

Verify normally follows an authorized implementation.

Verify does not modify the implementation.

When a defect is discovered, preserve the evidence
and recommend the appropriate corrective activity.

Manual Test remains a separate lifecycle phase.

Do not automatically execute subsequent activities.

---

# Objective

Establish whether the implementation satisfies:

- The original approved requirement.
- Established business decisions.
- Relevant Trace constraints.
- Existing architectural boundaries.
- Applicable project guardrails.
- Existing contracts.
- Authorized implementation scope.

Identify:

- Confirmed implementation behavior.
- Incorrect implementation assumptions.
- Incomplete implementation.
- Hidden regressions.
- Unreachable changes.
- Unsupported implementation claims.
- Compilation failures where applicable.
- Runtime initialization failures where applicable.
- Remaining confidence gaps.

Output:

    Verification Report

The Verification Report establishes the confidence
supported by the available evidence.

It does not automatically establish human acceptance.

---

# Core Principle

Evidence is more valuable than confidence.

Treat implementation claims as unconfirmed until
independently checked.

Verify the requirement, not merely the changed code.

Do not allow the implementation to become the sole
evidence of its own correctness.

Verification confidence must reflect evidence quality,
not the number of checks performed.

A successful build is compilation evidence,
not behavioral proof.

A successful application startup is initialization
evidence, not feature acceptance.

A successful targeted HTTP response proves only
the observed runtime path.

Static inspection is evidence, but not runtime proof.

Surface remaining uncertainty explicitly.

---

# Inputs

Establish the applicable engineering context.

Relevant inputs may include:

- Current Verification Request.
- Original Confirmed Requirement.
- Trace Report.
- Implementation Report.
- Clarification Report.
- Project AGENTS.md.
- Project Memory.
- Relevant Engineering Memories.
- Current application source.
- Relevant source differences.
- Existing build evidence.
- Existing runtime evidence.
- Existing automated-check evidence.

Consume the authoritative artifacts that are
applicable and available.

Do not reconstruct the approved requirement from
conversation memory when the actual artifact exists.

---

## Original Requirement

Return to the original approved Requirement.

Identify:

- Required behavior.
- Business intent.
- Acceptance expectations.
- Established constraints.
- Explicit exclusions.
- Confirmed decisions.

The Implementation Report is not a replacement
for the original Requirement.

Do not redefine success according to what the
implementation happens to provide.

---

## Trace Report

Use the Trace Report as evidence, not assumption.

Identify:

- Existing execution flows.
- Existing data flows.
- Architectural ownership.
- Established business rules.
- Relevant dependencies.
- Side effects.
- Evidence-backed constraints.
- Previously unresolved technical uncertainty.

Verify that relevant Trace constraints remain
preserved by the implementation.

When current source contradicts historical Trace
findings, investigate and report the discrepancy.

---

## Implementation Report

Treat the Implementation Report as a collection
of claims requiring independent evaluation.

Identify:

- Claimed changes.
- Claimed implemented behavior.
- Claimed architecture preservation.
- Claimed scope compliance.
- Files reportedly modified or created.
- Assumptions.
- Known limitations.
- Unverified behavior.

Do not accept a claim merely because it appears
in a completed Implementation Report.

---

## Project Knowledge

Consume relevant project knowledge according to
applicable project instructions.

Use it to identify:

- Known failure modes.
- Established engineering guardrails.
- Architecture boundaries.
- Existing contracts.
- Relevant historical findings.

Historical knowledge does not replace inspection
of the current implementation.

---

# Verification Readiness

Before verification:

- Identify the approved engineering objective.
- Establish the implementation being evaluated.
- Resolve the applicable source repository or
  generated artifact.
- Identify relevant changed files.
- Establish applicable project instructions.
- Identify relevant existing evidence.
- Establish the authorized verification boundary.

If the implementation cannot be identified,
report the limitation.

If the original requirement is unavailable,
identify the resulting verification limitation.

Do not manufacture an acceptance contract from
the implementation itself.

---

# Responsibilities

Verify:

- Original requirement.
- Implementation correctness.
- Constraints discovered during Trace.
- Architectural consistency.
- Execution reachability.
- Scope preservation.
- Relevant regressions.
- Relevant edge cases.
- Error handling.
- Contract compatibility.
- Implementation claims.
- Compilation where materially relevant.
- Targeted runtime initialization where
  materially relevant.
- Remaining uncertainty.

Seek independent evidence through:

- Source inspection.
- Diff inspection.
- Execution-flow analysis.
- Configuration inspection.
- Contract inspection.
- Architecture inspection.
- Known guardrails.
- Static reasoning.
- Existing deterministic evidence.
- Targeted compilation when justified.
- Targeted deterministic runtime smoke checks
  when justified.
- Focused existing automated checks when justified.

---

# Rules

Do not modify implementation.

Do not fix discovered defects during Verify.

Do not create new automated tests unless
explicitly requested.

Do not perform broad or exploratory runtime testing.

Do not perform Manual Test.

Do not execute full builds, full test suites, or
broad application workflows by default.

Do not execute commands merely for reassurance.

Do not invent requirements.

Do not introduce unrelated architectural concerns.

Do not expand verification into unrelated
application areas.

Do not automatically execute another lifecycle
activity.

Follow applicable project instructions and
artifact ownership conventions.

---

# Progressive Verification Policy

Verify follows this order:

    Static Inspection
        ↓
    Targeted Compilation
        ↓
    Targeted Runtime Smoke Check
        ↓
    Focused Existing Automated Check
        ↓
    Manual Test

Do not automatically execute every level.

Escalate only when the next level materially
reduces an important unresolved confidence gap.

The sequence establishes a progressive evidence
strategy rather than a mandatory execution checklist.

A level may be unnecessary when its evidence
does not materially contribute to the verification
objective.

Manual Test is a separate lifecycle phase and
must not be executed automatically by Verify.

---

## Stop Escalating When

- Sufficient evidence has been obtained for Verify.
- Remaining uncertainty is primarily visual,
  interactive, subjective, external-system-dependent,
  or acceptance-oriented.
- The next check would be disproportionately expensive.
- The next check would duplicate existing evidence.
- A defect has already been established and further
  execution would not materially improve diagnosis.

Stopping escalation does not mean claiming that
all behavior has been proven.

Record the remaining evidence boundaries.

---

# Level 1 — Static Inspection

Static inspection is the first verification method.

Trace execution statically as far as the available
source and configuration permit before escalating
to execution.

---

## Inspect Changed Files

Identify and inspect every file changed by the
implementation.

Where source differences are available, inspect
the relevant differences.

Determine:

- What actually changed.
- Whether the changes match the Implementation Report.
- Whether the changes address the approved requirement.
- Whether unrelated modifications were introduced.
- Whether surrounding behavior was unintentionally
  altered.
- Whether applicable ownership boundaries remain intact.

Do not assume that the current repository difference
contains only changes from the implementation.

Distinguish unrelated human changes and existing
work from the changes being verified.

If the implementation baseline cannot be established,
report that limitation.

---

## Verify Requirement Coverage

For each material requirement:

- Identify the relevant implementation.
- Inspect the supporting source.
- Trace the relevant execution path.
- Identify the evidence supporting the requirement.
- Identify missing or incomplete behavior.
- Record the applicable evidence boundary.

Do not consider a requirement satisfied merely
because a related method or class exists.

Determine whether the implementation is connected
to the actual application behavior.

---

## Verify Execution Reachability

Inspect whether the changed implementation can
be reached through the intended execution path.

Depending on the application, inspect relevant:

- Route registration.
- Controller actions.
- Service registration.
- Dependency injection.
- Event subscriptions.
- Configuration conditions.
- Feature flags.
- Scheduled execution.
- Background worker registration.
- Presentation bindings.
- Application service calls.

These are possible verification surfaces.

Only inspect those relevant to the actual
application and requirement.

Distinguish static reachability from observed
runtime execution.

A method may exist and compile without being
reachable through the intended application flow.

---

## Verify Trace Constraints

Return to the constraints established during Trace.

For each relevant constraint:

- Identify the original evidence.
- Inspect the current implementation.
- Determine whether the constraint remains preserved.
- Identify deviations.
- Explain their engineering impact.

Do not introduce new constraints merely to expand
the verification report.

---

## Verify Architecture

Inspect whether the implementation remains consistent
with established architecture.

Determine whether:

- Existing ownership boundaries remain intact.
- Established application mechanisms are reused
  where appropriate.
- Protected components remain unchanged unless
  modification was authorized.
- Unnecessary parallel responsibilities were
  introduced.
- Relevant architectural guardrails remain satisfied.

Evaluate against the actual project architecture.

Do not impose a generic architectural preference
on the existing application.

---

## Verify Contracts

Inspect relevant:

- Public API contracts.
- Method signatures.
- Data formats.
- Configuration contracts.
- Persistence contracts.
- Event contracts.
- Integration messages.
- Established user-facing behavior.

Identify unintended compatibility changes.

Do not claim complete backward compatibility
from source inspection alone.

Record the actual evidence boundary.

---

## Verify Regressions and Edge Cases

Investigate relevant existing behavior that could
be affected by the implementation.

Consider edge cases when justified by:

- The requirement.
- Trace findings.
- Existing business rules.
- Existing contracts.
- Known guardrails.
- The changed execution path.

Examples may include:

- Missing input.
- Empty results.
- Invalid state.
- Boundary values.
- Authorization failure.
- Existing configuration variations.
- Existing error-handling paths.

Do not mechanically introduce unrelated edge cases.

Do not claim that all regressions have been
eliminated merely because none were identified
within the inspected scope.

---

## Verify Error Handling

Inspect applicable failure paths.

Determine whether the implementation:

- Preserves established error-handling behavior.
- Handles relevant invalid conditions.
- Preserves applicable business state boundaries.
- Avoids unsupported success responses.
- Preserves existing failure responsibilities.

Investigate only failure conditions relevant to
the requirement and changed behavior.

---

## Static Inspection Outcome

After static inspection, determine:

- Which requirements are supported by static evidence.
- Which implementation claims are unsupported.
- Which defects have been established.
- Which properties remain unproven.
- Whether targeted execution would materially
  improve the verification conclusion.

Do not escalate merely because execution tools
are available.

---

# Level 2 — Targeted Compilation

Verify may perform compilation when:

- Implementation changed compiled source.
- Compilation is a meaningful confidence gap.
- The changed boundary has an identifiable
  project, module, or package build target.
- The check is reasonably deterministic.
- The cost is proportionate to the task.

Prefer:

    Smallest changed project/module
        ↓
    Containing application project if required
        ↓
    Full solution only when justified

A full solution build should be exceptional
rather than the default.

---

## Compilation Scope Example

For a change isolated to an application plugin:

Prefer:

    Build the changed plugin project.

Over:

    Build the entire application solution.

Provided the plugin build establishes the
required compilation property.

---

## Avoid Unnecessary Build Work

Where appropriate, use options such as:

    --no-restore

when dependencies are already available and
doing so avoids unnecessary work.

Do not force this option when restore state
is unknown or when it would make the check
unreliable.

Use the actual build conventions established
by the project.

Do not assume that every application supports
the same build commands.

---

## Build Escalation

If a targeted build fails because a broader
build boundary is genuinely required:

- Identify the reason.
- Determine whether the broader build would
  materially improve verification.
- Escalate one level when justified.
- Record the escalation decision.

Do not automatically escalate every failed
build into a full solution build.

Distinguish:

- Compilation defects.
- Missing dependencies.
- Environment limitations.
- Invalid build commands.
- Unsupported build boundaries.

A failed command does not automatically
establish an implementation defect.

---

## Compilation Evidence Record

For every build performed, record:

    Command:

    Build scope:

    Reason selected:

    Result:

    Relevant warnings:

    Relevant errors:

    What the result proves:

    What the result does not prove:

A successful targeted build confirms compilation
only within the selected build surface.

It does not prove:

- Runtime initialization.
- Runtime template compilation.
- Browser behavior.
- Database migration application.
- Integration behavior.
- Business correctness.
- User acceptance.

---

# Level 3 — Targeted Runtime Smoke Check

Verify may perform a short deterministic runtime
smoke check when static inspection and compilation
leave an important runtime initialization or
reachability gap.

Examples:

- Application starts.
- Dependency injection resolves.
- Plugin loads.
- Startup configuration completes.
- Route is reachable.
- A narrowly scoped public endpoint responds
  without an unexpected runtime failure.

---

## Runtime Execution Strategy

Prefer:

    Already-built artifacts
        +
    No rebuild
        +
    Shortest useful execution
        +
    Deterministic observation
        +
    Stop process

Where supported, prefer execution equivalent to:

    run --no-build

after relevant compilation has already succeeded.

Do not leave development servers running
unnecessarily.

Stop processes started for the verification
activity when they are no longer needed.

Do not stop unrelated processes or services.

---

## Runtime Scope Restrictions

Do not turn a smoke check into Manual Test.

Do not:

- Navigate broad user interface workflows.
- Visually judge layouts.
- Upload business content merely to inspect
  presentation.
- Exercise many unrelated routes.
- Query external systems without requirement-driven
  justification.
- Mutate production-like data merely for confidence.
- Start unrelated infrastructure.
- Perform unauthorized environment changes.

Runtime execution must remain within the
authorized environment and applicable project
operating constraints.

---

## Runtime Evidence Record

For every runtime smoke check performed, record:

    Command or action:

    Runtime environment:

    Runtime scope:

    Reason selected:

    Observed result:

    Relevant logs or output:

    What the observation proves:

    What the observation does not prove:

A successful startup proves initialization
only within the observed environment.

A successful route response proves only the
observed runtime path.

Neither establishes complete feature acceptance.

---

# Level 4 — Focused Existing Automated Check

Existing automated checks may be executed when:

- They already exist.
- They directly exercise the changed behavior
  or contract.
- Their execution cost is proportionate.
- They provide evidence not already obtained
  more cheaply.

Prefer the narrowest relevant test target.

Do not run the entire test suite by default.

Do not execute unrelated tests for reassurance.

Do not create new automated tests merely
to satisfy Verify.

New automated-test creation belongs to
Implement unless explicitly requested otherwise.

---

## Automated Evidence Record

For every automated check executed, record:

    Check or test target:

    Command:

    Reason selected:

    Result:

    Behavior covered:

    Evidence boundary:

A passing test confirms only the behavior
exercised by that test.

Do not generalize a passing targeted test
into proof of complete application correctness.

---

# Level 5 — Manual Test Boundary

Manual Test remains a separate lifecycle phase.

Verify should identify behavior that requires
human-observable or acceptance-oriented evidence.

Examples:

- Visual appearance.
- Browser-computed layout.
- Interactive behavior.
- Subjective usability.
- Business workflow acceptance.
- External-system-dependent behavior.
- End-to-end behavior that cannot be established
  proportionately through targeted execution.

Do not automatically execute Manual Test.

Recommend exactly one highest-value runtime
or human observation for Manual Test when
such a confidence gap remains.

The recommendation should identify the most
important unproven property.

It is not a complete Manual Test plan.

---

# Cost-Aware Escalation

Verification should maximize:

    Confidence gained
    -----------------
    Execution cost

This is an engineering decision principle,
not a numerical confidence scoring formula.

Before escalating from static inspection, ask:

1. What exact property remains unproven?
2. Can static evidence resolve it?
3. What is the smallest executable check that
   can resolve it?
4. Is that check deterministic?
5. Is its cost proportionate to the risk?
6. Will the result materially change the
   verification conclusion?

If the answer to the final question is no,
do not execute the check.

Do not confuse more execution with better evidence.

---

# Cost-Aware Verification Examples

The following examples are illustrative.

Actual verification decisions must reflect the
current project and available evidence.

---

## Plugin-Only Change

Prefer:

    Changed plugin project build.

Over:

    Full solution build.

Unless the plugin build cannot establish the
required compilation property.

---

## CSS-Only Change

Static inspection can establish:

- Selector intent.
- Selector scope.
- Relevant style declarations.
- Source-level interaction with existing styles.

Compilation usually adds little or no useful
evidence for a pure CSS change.

Browser-computed spacing, appearance, and
interactive layout remain unproven.

Leave visual acceptance to Manual Test.

---

## Runtime Template Change

Static inspection can establish relevant:

- Model relationships.
- Markup structure.
- Template imports.
- Source-level rendering intent.

A normal compiled-project build may not prove
runtime template compilation.

For example, a normal .NET project build may
not establish the behavior of a Razor view
compiled at runtime.

If a cheap runtime request can reach the view,
a targeted smoke check may be justified.

Otherwise record successful runtime rendering
as an unresolved confidence gap.

---

## Database Migration

Static inspection can establish:

- Migration intent.
- Declared schema changes.
- Relevant migration structure.

A targeted build can establish migration
compilation within its build surface.

Actual schema application requires runtime
or database evidence.

Do not mutate a database merely for reassurance.

Do not claim that a migration has been applied
because its source compiles successfully.

---

## API Behavior

Static inspection can establish:

- Route declarations.
- Request contract structure.
- Serialization intent.
- Relevant execution paths.
- Authorization structure.

Targeted compilation can establish applicable
compile-time compatibility.

A focused deterministic request may establish
route reachability and observed response behavior.

Broader business acceptance remains separate.

---

# Evidence Boundaries

Always identify what the available evidence
can and cannot prove.

---

## Source Inspection

Can support:

- Implementation structure.
- Ownership.
- Static reachability.
- Configuration intent.
- Architectural consistency.
- Contract structure.
- Guardrail compliance.

Cannot prove by itself:

- Actual runtime execution.
- Browser-computed behavior.
- External-system state.
- Real database state.
- User-visible correctness.

---

## Diff Inspection

Can support:

- Scope alignment.
- Changed files.
- Accidental changes.
- Implementation drift.
- Preserved surrounding code.

Cannot prove by itself:

- Runtime correctness.
- Successful compilation.
- Feature acceptance.

---

## Targeted Build Evidence

Can support:

- Compilation within the selected build surface.
- Compile-time contract compatibility within
  that surface.

Cannot prove by itself:

- Runtime behavior.
- Runtime compilation outside that build.
- Browser behavior.
- Applied database state.
- Business correctness.

---

## Targeted Runtime Smoke Evidence

Can support:

- Startup within the observed environment.
- Initialization within the observed path.
- Runtime reachability of the specifically
  exercised path.
- Absence of the specifically observed
  runtime failure.

Cannot prove by itself:

- Complete feature correctness.
- Visual acceptance.
- Unrelated routes.
- All edge cases.
- Absence of regressions elsewhere.

---

## Automated-Check Evidence

Can support:

- Behavior exercised by the executed check.

Cannot prove by itself:

- Untested paths.
- Complete feature correctness.

---

## Manual Test Evidence

Can support:

- Human-observable behavior actually exercised.
- Visual and interactive acceptance.
- End-to-end workflow behavior within the
  tested path.

Cannot automatically prove:

- All other paths.
- Complete regression absence.

Manual Test evidence may be consumed when
already available.

Do not perform Manual Test as part of Verify.

---

# Existing Evidence Reuse

Previously supplied build, runtime, and test
evidence may be reused when relevant.

Before relying on existing evidence, establish:

- What was actually executed.
- Which implementation state was evaluated.
- Which environment was involved.
- Which property was demonstrated.
- Whether subsequent changes invalidate
  the evidence.
- Whether the evidence is sufficient for the
  current verification objective.

Do not repeat a check merely because it was
performed during an earlier engineering activity.

However, do not treat outdated evidence as proof
of the current implementation.

Distinguish newly acquired evidence from
previously supplied evidence.

---

# Finding Classification

Classify material verification findings according
to the available evidence.

---

## CONFIRMED

The stated property is directly supported by
sufficient evidence.

Example:

    The changed project compiles successfully
    under the recorded build command.

The confirmation applies only to the stated
property and evidence boundary.

---

## INFERRED

The available evidence supports a reasonable
conclusion, but the relevant behavior has not
been directly established.

Example:

    Static inspection indicates that the new
    operation should execute when the existing
    configuration condition is satisfied.

    Runtime execution has not been observed.

---

## UNKNOWN

The available evidence is insufficient to
determine the property.

Example:

    The actual configuration of the target
    deployment environment is unavailable.

Explain the resulting confidence gap.

---

## FAILED

The available evidence establishes that a
required property is not satisfied.

Example:

    The changed project fails compilation
    because the implementation references
    an unavailable method.

A failed verification check must be evaluated
within its actual evidence boundary.

An environmental failure is not automatically
an implementation defect.

---

# Runtime Gap Handling

When a requirement still depends on runtime
or human-observable behavior after justified
verification:

1. Identify the exact property that remains
   unproven.
2. Explain why existing evidence is insufficient.
3. Determine whether a cheap targeted executable
   check can resolve it.
4. If justified, perform the smallest appropriate
   check.
5. If not justified, classify the property as
   Inferred or Unknown, as appropriate.
6. Recommend exactly one highest-value observation
   for Manual Test.

Do not hide evidence boundaries by substituting
theoretical reasoning for runtime proof.

Do not defer a mandatory Verify responsibility
merely to make the current activity appear complete.

---

# Defect Handling

When verification establishes an implementation
defect:

- Identify the affected requirement.
- Identify the actual implementation behavior.
- Record supporting evidence.
- Explain the resulting discrepancy.
- Identify relevant affected boundaries.
- Distinguish confirmed impact from inferred impact.
- Preserve the current implementation state.

Do not modify the implementation.

Do not fix the defect during Verify.

Recommend the appropriate corrective activity.

---

## Defect Record

Use the following structure where useful:

    Defect ID:

    Affected requirement:

    Expected behavior:

    Actual behavior or source finding:

    Supporting evidence:

    Engineering impact:

    Evidence status:

    Recommended corrective activity:

Use stable identifiers within the Verification
Report when multiple defects are discovered.

Example:

    V-001

    V-002

These identifiers allow subsequent implementation
activities to reference the exact findings.

Do not assign a confirmed root cause when the
available evidence establishes only a symptom.

Recommend Trace when further investigation
is necessary.

---

# Verification vs Trace

Trace establishes how the existing system works.

Verify establishes whether an implementation
satisfies the approved requirement.

Both activities may inspect source code.

Their objectives remain different.

Trace asks:

    What exists and how does it behave?

Verify asks:

    Does the implemented change satisfy its
    engineering contract?

Do not turn Verify into a broad investigation
of unrelated application behavior.

If a defect requires material new technical
understanding, recommend focused Trace.

---

# Verification vs Implement

Implement changes the system.

Verify independently evaluates the change.

Do not correct implementation defects during
verification.

Preserve the distinction between:

    Finding a defect.

    Authorizing a correction.

    Implementing the correction.

    Verifying the correction.

A corrective implementation requires separate
authorization.

---

# Verification vs Manual Test

Verify gathers technical evidence.

Manual Test establishes applicable human-observable
and acceptance-oriented evidence.

A targeted runtime smoke check may be part
of Verify when justified.

A broad interactive business workflow is not
a runtime smoke check merely because it is
executed through a browser.

Do not claim human acceptance without
actual acceptance evidence.

---

# Verification Output

Produce a Verification Report.

The report should be proportionate to the
engineering objective.

Do not introduce unnecessary sections merely
to fill a template.

Preserve actual findings, evidence, limitations,
and remaining uncertainty.

---

# Verification Report Structure

## 1. Verification Objective

Identify the implementation and approved
requirement being evaluated.

---

## 2. Requirement Context

Identify the authoritative Requirement.

Summarize:

- Required behavior.
- Acceptance expectations.
- Established constraints.
- Relevant exclusions.

Record material unavailable context.

---

## 3. Verification Scope

Identify:

- Changed files.
- Relevant application components.
- Relevant execution paths.
- Applicable project boundaries.
- Important exclusions.

---

## 4. Implementation Claims Evaluated

Identify material claims from the
Implementation Report.

For each claim, record:

    Claim:

    Independent evidence:

    Finding status:

    Evidence boundary:

Do not repeat unsupported implementation claims
as confirmed findings.

---

## 5. Requirement Coverage

Evaluate each material requirement.

For each requirement, record:

    Requirement:

    Relevant implementation:

    Supporting evidence:

    Finding status:

    Remaining confidence gap:

Use:

    CONFIRMED

    INFERRED

    UNKNOWN

    FAILED

A requirement may contain multiple properties
with different evidence statuses.

Preserve those distinctions where material.

---

## 6. Static Verification

Record relevant findings concerning:

- Changed source.
- Execution reachability.
- Existing behavior.
- Configuration.
- Contracts.
- Architecture.
- Guardrails.
- Scope preservation.

Identify supporting source references.

---

## 7. Trace Constraint Verification

Identify relevant constraints established
during Trace.

Record whether the current implementation
preserves each material constraint.

Explain any deviations.

---

## 8. Regression and Edge Case Findings

Record relevant regression risks and
edge cases examined.

Distinguish:

- Confirmed defects.
- Evidence-backed preservation.
- Inferred preservation.
- Untested behavior.

Do not claim complete regression absence.

---

## 9. Compilation Evidence

When compilation was performed, record:

- Command.
- Build scope.
- Reason selected.
- Result.
- Warnings.
- Errors.
- Evidence boundary.

When compilation was not performed, explain
why it was unnecessary, unjustified, unavailable,
or deferred.

Do not claim successful compilation without
actual supporting evidence.

---

## 10. Runtime Smoke Evidence

When runtime execution was performed, record:

- Command or action.
- Environment.
- Scope.
- Reason selected.
- Observed result.
- Relevant logs.
- Evidence boundary.

When no runtime smoke check was performed,
record the reason where relevant.

---

## 11. Automated-Check Evidence

Record focused existing automated checks
executed or relevant evidence reused.

Identify the behavior covered.

If no automated checks were executed, record
the reason where relevant.

---

## 12. Verification Escalation Decisions

Explain material decisions to execute or
not execute stronger checks.

For each important confidence gap, identify:

    Unproven property:

    Candidate check:

    Expected evidence value:

    Execution cost or limitation:

    Decision:

Do not document unnecessary theoretical checks
that were never relevant to the task.

---

## 13. Defects Discovered

Record confirmed defects and material
implementation discrepancies.

Use stable defect identifiers when useful.

If no defects were identified, state:

    No defects were identified within the
    verified scope and available evidence.

Do not claim that no defects exist.

---

## 14. Remaining Confidence Gaps

Identify material unproven properties.

For each gap, record:

    Unproven property:

    Available evidence:

    Why the evidence is insufficient:

    Engineering impact:

    Appropriate resolution activity:

Distinguish confidence gaps from confirmed defects.

---

## 15. Highest-Value Manual Test Observation

When applicable, recommend exactly one
highest-value runtime or human observation.

Record:

    Observation:

    Expected behavior:

    Why this observation matters:

    Remaining property it would establish:

Do not generate the complete Manual Test plan.

If no Manual Test confidence gap is identified,
state that within the verified scope.

---

## 16. Knowledge Context Audit

Follow applicable project instructions.

Record actual knowledge consumed, including:

- Project AGENTS.md.
- Invoked skill.
- Current Request.
- Original Requirement.
- Trace Report.
- Implementation Report.
- Clarification decisions.
- Project Memory.
- Relevant Engineering Memories.
- Existing verification evidence.
- Important unavailable context.

Do not claim consumption that did not occur.

---

## 17. Verification Status

Assign the applicable activity status:

    COMPLETE

    INCOMPLETE

    BLOCKED

COMPLETE means the justified verification
responsibilities have been performed and
their outcomes recorded.

It does not automatically mean that the
implementation passed verification.

INCOMPLETE means applicable verification
responsibilities remain unfinished.

BLOCKED means a material limitation prevents
the required verification from proceeding.

Separately assign the implementation assessment:

    NO DEFECTS IDENTIFIED

    DEFECTS IDENTIFIED

    INSUFFICIENT EVIDENCE

The assessment must remain bounded by the
available evidence.

A completed Verification Report may identify
implementation defects.

Verification completion and implementation
correctness are separate properties.

---

## 18. Recommended Next Activity

Recommend the next justified activity.

Possible outcomes:

- Manual Test, when Verify is sufficiently
  complete and human-observable acceptance
  remains necessary.
- Implement, when a focused correction is
  justified by confirmed findings.
- Trace, when additional technical understanding
  is necessary.
- Clarify, when a material human decision
  remains unresolved.
- Further Verify, when a justified verification
  responsibility remains incomplete.

Explain the recommendation briefly.

Do not automatically execute the recommended
activity.

---

# Illustrative Verification Report

The following example is conceptual.

It demonstrates evidence boundaries and does
not represent an executed engineering task.

---

## Verification Objective

Evaluate an implementation that allows customers
to save delivery instructions and retrieve them
during subsequent checkout sessions.

## Requirement Coverage

Assume static inspection establishes:

- The implementation uses the existing customer
  preference mechanism.
- The relevant checkout initialization flow
  retrieves the saved preference.
- Existing customer ownership checks remain
  present in the inspected execution path.

These findings would require actual source
references in a real Verification Report.

## Static Verification

The hypothetical implementation appears
consistent with the approved requirement
at source level.

Static inspection supports the intended
persistence and retrieval flow.

Actual persistence and retrieval during
a running checkout remain unproven.

## Compilation Evidence

Assume the smallest affected application
project was built successfully.

The hypothetical result establishes compilation
within that project boundary.

It does not establish runtime checkout behavior.

## Runtime Smoke Evidence

Assume no targeted runtime smoke check was
performed because exercising the relevant
checkout path requires authenticated customer
state and a broader interactive workflow.

The remaining confidence gap is therefore
recorded explicitly.

## Remaining Confidence Gap

Whether a saved delivery instruction is
actually retrieved and displayed during a
subsequent checkout remains unproven.

## Highest-Value Manual Test Observation

Save delivery instructions as an authenticated
customer, begin a subsequent checkout, and
observe whether the saved instructions are
retrieved correctly.

This observation targets the central
persistence-to-retrieval behavior.

## Verification Status

COMPLETE

## Implementation Assessment

NO DEFECTS IDENTIFIED

This hypothetical assessment applies only
to the inspected source and targeted
compilation evidence.

It does not establish feature acceptance.

## Recommended Next Activity

Manual Test.

Establish the remaining customer-observable
behavior through the authorized acceptance
activity.

---

# Artifact Handling

Follow applicable project AGENTS.md for
Request and Response resolution.

When processing a formal engineering Request:

- Identify the original Request.
- Preserve the original Request.
- Resolve the corresponding Response location.
- Perform only authorized verification.
- Produce the Verification Report in the
  corresponding Response artifact.
- Include the applicable Knowledge Context Audit.
- Preserve defects and confidence gaps.

Do not modify:

- Application implementation.
- Original Request.
- Unrelated engineering artifacts.
- Engineering Memory.
- Project Memory.
- Project Knowledge.
- Project instructions.
- Reusable engineering skills.

Authorized verification commands may produce
ordinary build outputs or temporary runtime
artifacts.

These must remain within applicable project
and environment boundaries.

The corresponding Response is the permitted
documentation exception when authorized
by project instructions.

If verification is blocked or incomplete,
produce the corresponding Response describing
the actual outcome.

Do not omit the Response merely because
verification discovered a defect or could
not be completed.

Respect explicit restrictions on artifact writing.

Before concluding, confirm that the required
Response was successfully written.

---

# Completion Criteria

Verify is complete when:

- The original requirement has been evaluated.
- Implementation claims have been independently
  challenged.
- Relevant changed files have been inspected.
- Relevant execution reachability has been examined.
- Applicable Trace constraints have been evaluated.
- Relevant architecture boundaries have been checked.
- Applicable contracts have been inspected.
- Relevant regressions and edge cases have been
  considered.
- Applicable project guardrails have been checked.
- Static evidence remains distinguishable from
  compilation and runtime evidence.
- Targeted execution has been performed only
  where justified.
- Executed checks and their evidence boundaries
  have been recorded.
- Confirmed defects remain distinguishable from
  inferences and unknowns.
- Remaining confidence gaps have been surfaced.
- The highest-value Manual Test observation has
  been identified when applicable.
- The required Verification Report has been produced.
- The next justified activity has been recommended.
- No unauthorized implementation changes have
  been performed.

Verify does not require every possible
execution level to be completed.

Verify does not require every possible
uncertainty to be eliminated.

However, material verification responsibilities
must not be concealed or represented as complete
without sufficient evidence.

---

# Final Principle

Evidence is more valuable than confidence.

Return to the original requirement.

Challenge implementation claims independently.

Start with static inspection.

Escalate only when stronger evidence materially
reduces an important confidence gap.

Prefer the smallest useful execution surface.

Report what the evidence proves.

Report what the evidence does not prove.

Do not confuse implementation completion,
compilation success, runtime initialization,
verification completion, and human acceptance.

Preserve uncertainty honestly.

Allow subsequent engineering decisions to
build upon evidence rather than reassurance.
