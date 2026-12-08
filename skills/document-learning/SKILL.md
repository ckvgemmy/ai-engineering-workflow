---
name: document-learning
description: Use when an engineering activity has accumulated investigation, implementation, verification, or acceptance evidence that should be consolidated into a reusable learning document. Preserve the evolution of understanding, not merely the final solution.
---

# Purpose

Preserve engineering knowledge.

Documentation should capture understanding rather
than merely recording implementation.

The objective is to produce a synthesized learning
document that allows a future engineer or AI agent
to understand:

- What problem was being addressed.
- What was initially understood.
- How the investigation progressed.
- What was discovered.
- Why understanding changed.
- Why engineering decisions were made.
- What was ultimately established.
- What remains uncertain.
- What knowledge can be reused.

The engineering task may end.

The understanding should remain.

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

Document Learning consolidates understanding
established during the engineering journey.

It does not repeat the engineering activities
that produced the original evidence.

It does not perform new implementation.

It does not independently establish verification
or human acceptance.

Document Learning may also be useful after an
investigation-only activity when meaningful
engineering understanding has been established.

When the underlying activity remains incomplete,
preserve that limitation explicitly.

Do not represent an unfinished engineering journey
as a successfully completed implementation.

---

# Objective

Produce one consolidated learning document that
preserves:

- Requirement.
- Investigation journey.
- Initial assumptions.
- Discoveries.
- Dead ends.
- Changing understanding.
- Implementation decisions.
- Architectural discoveries.
- Verification evidence.
- Manual testing observations where available.
- Important risks.
- Lessons learned.
- Reusable engineering knowledge.
- Remaining uncertainty.

Output:

    Consolidated Learning Document

Save the learning document alongside the existing
investigation documents according to applicable
project conventions.

---

# Core Principle

Capture understanding, not just outcomes.

A useful learning document explains not only
what was done, but why.

Do not collapse the engineering journey into
a description of the final solution.

Preserve the discoveries that made the final
solution possible.

The investigation often contains more reusable
knowledge than the implementation itself.

---

# Inputs

Read all relevant investigation documents
associated with the engineering task.

Applicable inputs may include:

- Original Requirement.
- Clarification Reports.
- Trace Reports.
- Implementation Reports.
- Verification Reports.
- Manual Testing Plans.
- Actual manual testing observations.
- Corrective implementation reports.
- Subsequent verification reports.
- Human acceptance decisions.
- Relevant execution transcripts.
- Supplied runtime evidence.
- Relevant engineering knowledge.
- Project instructions.

Do not assume that every engineering task
contains every lifecycle artifact.

Consume the actual available evidence.

Do not claim to have read documents that
were not consumed.

---

# Source Consumption

## Establish the Engineering Journey

Identify the task or investigation being documented.

Locate the associated engineering artifacts.

Determine:

- Which activities were performed.
- Which activities were repeated.
- Which decisions were made.
- Which findings changed the engineering direction.
- Which activities remain incomplete.
- Which evidence supports the final understanding.

Do not rely solely on the latest Implementation
Report when earlier investigation artifacts
are available.

The final implementation may not explain why
earlier approaches were rejected.

---

## Read the Original Requirement

Preserve:

- Original business objective.
- Problem statement.
- Expected behavior.
- Scope.
- Constraints.
- Acceptance expectations.

If the Requirement evolved during the journey,
preserve the meaningful changes and their reasons.

Do not rewrite the original Requirement to make
the final implementation appear inevitable.

---

## Read the Investigation Evidence

Consume relevant Trace Reports and investigation
artifacts.

Identify:

- Existing system behavior.
- Relevant execution flows.
- Data ownership.
- Architectural boundaries.
- Established business rules.
- Dependencies.
- Side effects.
- Root cause findings.
- Important constraints.
- Previously unresolved uncertainty.

Preserve the evidence that materially changed
understanding.

---

## Read the Implementation Evidence

Consume relevant Implementation Reports.

Identify:

- Actual changes performed.
- Existing mechanisms reused.
- Architecture decisions.
- Alternatives considered.
- Assumptions introduced.
- Constraints preserved.
- Implementation limitations.
- Corrective changes.

Do not treat implementation claims as proof
of successful runtime behavior.

---

## Read the Verification Evidence

Consume relevant Verification Reports.

Identify:

- Independently established findings.
- Source-level evidence.
- Compilation evidence.
- Runtime observations.
- Existing automated-check results.
- Defects discovered.
- Remaining confidence gaps.
- Evidence limitations.

Preserve the distinction between implementation
intent and verified behavior.

---

## Read Manual Testing and Acceptance Evidence

When available, consume actual manual testing
observations and human acceptance decisions.

Identify:

- Expected behavior.
- Observed behavior.
- Unexpected results.
- Environment-specific findings.
- Failed or blocked scenarios.
- Corrective activities.
- Final acceptance status.

A Manual Testing Plan is not evidence that
testing occurred.

Do not infer human acceptance from a prepared
test plan or successful compilation.

---

## Use Execution Transcripts When Relevant

Execution transcripts may contain useful reasoning,
investigation evidence, and discoveries that were
not fully preserved in the final reports.

Consume relevant transcript evidence when
available and authorized.

Do not reproduce the entire transcript.

Extract the portions that materially explain:

- How understanding evolved.
- Why an assumption changed.
- Why an investigation direction was abandoned.
- Why a decision was made.
- How a defect was discovered.
- What evidence established the final understanding.

Do not treat every statement in an execution
transcript as an established fact.

A transcript may contain hypotheses, mistakes,
incomplete reasoning, and superseded conclusions.

Evaluate its content against the wider
engineering evidence.

---

# Responsibilities

Document Learning should:

- Preserve the original engineering objective.
- Reconstruct the meaningful investigation journey.
- Preserve important assumptions.
- Explain how understanding changed.
- Preserve discoveries and dead ends.
- Explain implementation decisions.
- Preserve architectural understanding.
- Consolidate verification evidence.
- Preserve actual acceptance observations.
- Identify important risks.
- Extract reusable engineering knowledge.
- Preserve unresolved uncertainty.
- Produce one coherent learning document.

Documentation should allow future readers to
understand the engineering journey without
needing the original conversation.

---

# Rules

Do not modify application source.

Do not perform new implementation.

Do not perform new verification.

Do not execute manual tests.

Do not redesign the solution.

Do not invent investigation history.

Do not invent alternatives that were never
considered.

Do not invent reasoning that was never established.

Do not present assumptions as confirmed facts.

Do not claim successful acceptance without
supporting evidence.

Do not erase meaningful failed approaches.

Do not reproduce every historical artifact
without synthesis.

Do not automatically update Engineering Memory,
Project Memory, or Project Knowledge.

Do not automatically execute another lifecycle
activity.

Follow applicable project instructions and
artifact ownership conventions.

---

# Documentation Principles

## Preserve Understanding

Explain not only what happened, but why.

Prefer explaining:

- System behavior.
- Execution flow.
- Architectural relationships.
- Business rules.
- Responsibility boundaries.
- Engineering decisions.
- Evidence that changed understanding.

Avoid reducing the document to a list of
modified files.

File changes are useful supporting information.

They are not a substitute for understanding.

---

## Preserve the Journey

Capture the meaningful evolution of understanding.

A typical engineering journey may contain:

    Initial understanding
        ↓
    Investigation
        ↓
    Discovery
        ↓
    Revised understanding
        ↓
    Implementation decision
        ↓
    Verification
        ↓
    Further discovery
        ↓
    Corrective activity
        ↓
    Established understanding

Not every task follows this exact sequence.

Preserve the sequence supported by the
actual engineering artifacts.

Do not manufacture a clean linear journey
when the investigation was iterative.

---

## Preserve Initial Assumptions

Record material assumptions that influenced
the investigation.

For each important assumption, identify:

- What was initially believed.
- Why that belief appeared reasonable.
- What evidence supported or challenged it.
- Whether the assumption was confirmed,
  revised, rejected, or left unresolved.

Do not preserve every minor assumption.

Focus on assumptions that materially affected
engineering understanding or decisions.

---

## Preserve Dead Ends

A rejected approach may contain valuable
engineering knowledge.

When an investigation direction or implementation
approach was abandoned, preserve:

- The original hypothesis or approach.
- Why it appeared relevant.
- What evidence challenged it.
- Why it was abandoned.
- What was learned from it.

Do not describe a rejected approach as an
implementation failure unless that is what
the evidence establishes.

A hypothesis rejected through investigation
may represent successful engineering learning.

---

## Preserve Evidence

Clearly distinguish:

- Confirmed facts.
- Observations.
- Inferences.
- Assumptions.
- Hypotheses.
- Unknowns.

Do not present an earlier hypothesis as
established behavior merely because it
appears in a historical report.

Where later evidence supersedes earlier
understanding, explain the transition.

Preserve important evidence references.

---

## Explain Systems

Prefer system-level understanding over
implementation-only descriptions.

For example:

    Implementation-only description:

        Modified the order service and added
        a new method.

    System-oriented explanation:

        Order completion is owned by an existing
        application service that coordinates
        persistence, state transitions, and
        downstream events.

        The new operation delegates to that
        service rather than duplicating its
        responsibilities.

The second explanation preserves knowledge
that can inform future engineering work.

Only make such statements when supported by
the actual engineering evidence.

---

## Extract Reusable Knowledge

Identify knowledge that may remain useful
beyond the current task.

Applicable categories include:

- Architectural patterns.
- Engineering principles.
- System behavior.
- Business rules.
- Ownership boundaries.
- Integration responsibilities.
- Common pitfalls.
- Trade-offs.
- Failure modes.
- Evidence limitations.
- Investigation techniques.
- Verification strategies.

Distinguish project-specific findings from
potentially transferable engineering principles.

Do not turn one observed implementation
into a universal engineering rule.

---

## Keep Knowledge Searchable

Use standard Markdown.

Prefer:

- Descriptive titles.
- Meaningful headings.
- Logical sections.
- Concise paragraphs.
- Relevant technical terminology.
- Source references.
- Tables when useful.
- Text diagrams when they improve understanding.

Avoid editor-specific formatting.

The document should remain readable in plain
text and useful across different editors,
version control systems, and AI agents.

---

## One Primary Responsibility

The learning document should preserve the
understanding associated with one engineering
task or coherent investigation.

Do not mix unrelated project topics into
the same document.

Do not turn the learning document into
a complete project architecture manual.

Focused documents are easier to retrieve,
maintain, and reuse.

---

# Synthesis Strategy

## 1. Establish the Original Objective

Identify the problem the engineering activity
was intended to address.

Preserve the original business intent.

Explain the starting context sufficiently
for a future reader.

Do not assume the reader has access to
the original conversation.

---

## 2. Establish the Initial Understanding

Identify what was understood before
investigation began.

Distinguish:

- Confirmed starting facts.
- Initial expectations.
- Assumptions.
- Important unknowns.

This establishes the starting point against
which subsequent discoveries can be understood.

---

## 3. Reconstruct the Meaningful Journey

Identify the discoveries that materially
changed engineering understanding.

For each meaningful discovery, explain:

    Previous understanding:

    Investigation or observation:

    Supporting evidence:

    Revised understanding:

    Engineering implication:

Do not mechanically apply this structure
to every minor investigation step.

Use it where the evolution of understanding
would otherwise be lost.

---

## 4. Explain Architectural Discoveries

Preserve relevant discoveries concerning:

- Component ownership.
- Execution boundaries.
- Data ownership.
- Integration responsibilities.
- Existing extension mechanisms.
- State transitions.
- Persistence behavior.
- Side effects.
- Configuration dependencies.

Explain why these discoveries matter.

Do not introduce architecture descriptions
unsupported by the actual investigation.

---

## 5. Explain Engineering Decisions

For each material engineering decision,
preserve:

- The decision.
- The evidence informing the decision.
- The constraints involved.
- Alternatives actually considered.
- Relevant trade-offs.
- The reason the selected direction
  was appropriate.

Do not invent alternative approaches merely
to make the decision appear more sophisticated.

Preserve the actual reasoning available
from the engineering artifacts.

---

## 6. Consolidate Implementation Understanding

Explain the implemented behavior and how
it fits within the existing system.

Identify:

- Existing mechanisms reused.
- New responsibilities introduced.
- Existing responsibilities preserved.
- Material implementation boundaries.
- Important implementation limitations.

Reference relevant source locations when
they contribute to future understanding.

Do not reproduce large portions of source
code unnecessarily.

The learning document should explain the
implementation rather than duplicate it.

---

## 7. Consolidate Verification and Acceptance

Identify what was actually established
through verification and testing.

Preserve the evidence boundary of each
material finding.

Examples:

    Confirmed through source inspection.

    Confirmed through targeted compilation.

    Observed during runtime execution.

    Confirmed by human manual testing.

    Accepted by the designated human.

    Inferred but not directly observed.

    Not established.

Do not merge these different evidence
categories into a generic statement that
the implementation works.

---

## 8. Preserve Corrections and Iteration

When the engineering activity required
multiple implementation or verification
cycles, preserve the meaningful iterations.

Explain:

- What was initially implemented.
- What subsequent evidence revealed.
- Which assumption or behavior was incorrect.
- What corrective activity followed.
- What the correction established.
- What remains unverified.

Do not erase earlier discoveries merely
because a later correction succeeded.

The correction journey may be the most
valuable part of the learning document.

---

## 9. Reflect on Expectations and Reality

Identify important differences between:

- What was expected.
- What the existing system actually did.
- What the implementation initially produced.
- What verification established.
- What the human ultimately observed.

Explain the engineering significance
of those differences.

Reflection transforms historical evidence
into reusable understanding.

---

## 10. Extract the Essence

Distill the most durable knowledge from
the engineering journey.

The Essence should answer:

- What do we now understand?
- What should future engineers remember?
- What assumptions should not be repeated?
- What established behavior should be preserved?
- What investigation techniques were useful?
- What remains uncertain?

The Essence is a concise synthesis.

It is not a replacement for the supporting
journey and evidence.

---

# Evidence Discipline

## Confirmed Fact

A finding directly supported by sufficient
available evidence.

Record the supporting source or artifact.

---

## Observation

Something actually observed during
investigation, execution, or testing.

Preserve relevant environmental context.

---

## Inference

A reasonable conclusion derived from
available evidence that has not been
directly established.

Clearly identify the evidence boundary.

---

## Assumption

A condition relied upon without sufficient
confirmation.

Identify whether the assumption remains
active or was subsequently resolved.

---

## Hypothesis

A possible explanation requiring additional
evidence.

Do not promote a hypothesis into a confirmed
finding without supporting evidence.

---

## Unknown

Relevant information that remains
unestablished.

Preserve unknowns that could affect future
engineering decisions.

---

# Handling Conflicting Evidence

Historical engineering artifacts may
contain conflicting conclusions.

When conflicting evidence is discovered:

- Identify the conflicting findings.
- Identify their original evidence.
- Establish their sequence where possible.
- Determine whether later evidence
  supersedes earlier understanding.
- Preserve the reason for the change.
- Identify unresolved contradictions.

Do not silently reconcile conflicting
findings by selecting the most convenient
interpretation.

If the conflict cannot be resolved from
available evidence, preserve it as an
explicit uncertainty.

Do not perform new Trace or Verify merely
to make the learning document complete.

---

# Handling Incomplete Engineering Journeys

Not every engineering activity reaches
successful implementation or acceptance.

A learning document may still preserve
valuable understanding from:

- Investigation-only work.
- Abandoned approaches.
- Blocked implementations.
- Failed verification.
- Incomplete manual testing.
- Unresolved architectural decisions.
- Proof-of-concept activities.

Record the actual engineering status.

Do not manufacture successful closure.

A failed implementation can still produce
valuable engineering knowledge.

---

# Documentation Building Blocks

The knowledge documentation framework
provides the following building blocks.

Not every learning document requires
every building block.

Choose the structure that best preserves
the actual engineering understanding.

---

## Requirement

Capture:

- Business objective.
- Problem statement.
- Expected behavior.
- Scope.
- Constraints.
- Success criteria.

---

## Journey

Capture:

- Initial understanding.
- Investigation.
- Experiments.
- Observations.
- Discoveries.
- Dead ends.
- Changing understanding.
- Corrective iterations.

---

## Reflection

Capture:

- Expectations versus reality.
- Incorrect assumptions.
- Misleading signals.
- Architectural insights.
- Important trade-offs.
- Lessons learned.

---

## Essence

Distill the reusable knowledge.

Capture:

- Established understanding.
- Durable engineering principles.
- Important system behavior.
- Transferable lessons.
- Relevant cautions.
- Remaining uncertainty.

---

## Reference

Preserve references needed to understand
or revisit the learning.

Examples:

- Original Requirement.
- Trace Reports.
- Implementation Reports.
- Verification Reports.
- Manual testing evidence.
- Execution transcripts.
- Relevant source locations.
- Architecture documents.
- External contracts.

References should support retrieval
and evidence traceability.

Do not invent references.

---

# Document Learning vs Historical Artifacts

Historical engineering artifacts preserve
individual engineering activities.

Examples:

    Requirement Response

    Trace Response

    Implementation Response

    Verification Response

    Manual Testing Plan

    Execution Transcript

Document Learning synthesizes understanding
across those activities.

It should not simply concatenate them.

Historical artifacts remain the detailed
evidence of what occurred.

The learning document explains what those
activities collectively established.

Preserve the original artifacts.

---

# Document Learning vs Engineering Memory

Document Learning preserves the meaningful
engineering journey.

Engineering Memory consolidates durable
technical understanding for future
engineering execution.

These responsibilities are related but
not identical.

Document Learning emphasizes:

- Original context.
- Evolution of understanding.
- Investigation reasoning.
- Discoveries.
- Dead ends.
- Engineering decisions.
- Reflection.
- Lessons learned.

Engineering Memory emphasizes:

- Current established understanding.
- Reusable technical findings.
- Architecture boundaries.
- Engineering guardrails.
- Known failure modes.
- Important unresolved uncertainty.
- Knowledge useful to future agents.

The learning document may become an input
to Engineering Memory.

Do not automatically update Engineering
Memory during Document Learning.

Engineering Memory maintenance requires
its own authorized activity.

---

# Document Learning vs Project Memory

Project Memory provides project-level
orientation and knowledge routing.

Document Learning focuses on the current
engineering task or coherent investigation.

Do not expand the learning document into
a synthesis of the entire project.

Do not update Project Memory as part
of this skill.

---

# Document Learning vs Project Knowledge

Project Knowledge provides consolidated
project understanding for broader
reasoning and collaboration.

Document Learning preserves the specific
engineering journey from which useful
knowledge may later be synthesized.

Do not update Project Knowledge as part
of this skill.

---

# Output Structure

Produce one consolidated learning document.

The following structure is recommended.

Adapt it proportionately to the engineering
activity.

Do not introduce unnecessary sections
merely to fill a template.

---

## 1. Title

Use a descriptive title identifying the
engineering topic.

The title should help future engineers
discover the document.

---

## 2. Context and Requirement

Explain:

- Original engineering objective.
- Business intent.
- Starting context.
- Expected behavior.
- Important constraints.

---

## 3. Initial Understanding

Record:

- Starting facts.
- Initial expectations.
- Material assumptions.
- Important unknowns.

---

## 4. Investigation Journey

Explain the meaningful sequence of:

- Investigations.
- Observations.
- Discoveries.
- Rejected hypotheses.
- Revised understanding.

Preserve supporting evidence.

---

## 5. Architectural Discoveries

Explain the established system behavior,
responsibility boundaries, and architectural
relationships that materially affected
the engineering activity.

---

## 6. Engineering Decisions

Explain important decisions and why
they were made.

Preserve relevant evidence, alternatives,
constraints, and trade-offs.

---

## 7. Implementation Understanding

Describe the actual implementation and
how it fits within the existing system.

Identify material limitations.

---

## 8. Verification and Acceptance

Consolidate actual verification and
manual testing evidence.

Distinguish confirmed behavior from
inferred or unverified behavior.

Record human acceptance only when
explicitly established.

---

## 9. Corrections and Iterations

Include meaningful corrective activities
when applicable.

Explain why they were necessary and
what was learned.

---

## 10. Reflection

Explain:

- Expectations versus reality.
- Incorrect assumptions.
- Misleading signals.
- Important discoveries.
- Engineering trade-offs.
- Lessons learned.

---

## 11. Essence

Summarize the most reusable engineering
understanding.

Distinguish project-specific findings
from transferable principles.

---

## 12. Risks and Remaining Unknowns

Preserve material limitations and
unresolved questions.

Do not conceal uncertainty merely
because the task has concluded.

---

## 13. References

Identify the actual engineering artifacts
and evidence consumed.

Include meaningful source locations
where useful.

---

## 14. Engineering Status

Record the actual state of the
underlying engineering activity.

Examples:

    Investigation completed.

    Implementation completed.

    Verification completed with defects.

    Manual acceptance pending.

    Human acceptance established.

    Engineering activity blocked.

Do not confuse learning document
completion with engineering completion.

---

# Illustrative Learning Document

The following example is conceptual.

It demonstrates the intended synthesis
methodology.

It does not represent an executed
engineering task.

---

## Understanding Customer Preference Ownership

### Context and Requirement

Customers should be able to save delivery
instructions and retrieve them during
subsequent checkout sessions.

The existing checkout and customer
ownership boundaries must be preserved.

### Initial Understanding

The initial assumption was that the new
capability might require a dedicated
persistence mechanism.

The existing customer preference
architecture was not yet understood.

### Investigation Journey

Assume Trace discovered that the application
already provided a customer-owned preference
mechanism.

This changed the engineering understanding.

The problem was no longer primarily about
introducing new persistence.

It became a question of whether the existing
preference mechanism could represent the
required value and participate in checkout.

Further hypothetical investigation established
that the existing mechanism supported the
required stored value.

The original assumption that dedicated
persistence might be necessary was therefore
rejected.

### Architectural Discovery

In this illustrative scenario, customer
preference ownership already existed within
an established application boundary.

Checkout consumed customer information
through existing service relationships.

The important discovery was the distinction
between introducing a new business capability
and introducing a new technical subsystem.

A new business capability did not necessarily
require a new persistence responsibility.

### Engineering Decision

The hypothetical implementation reused
the existing customer preference mechanism.

This avoided introducing parallel ownership
and persistence responsibilities.

The decision was based on the established
capability of the existing mechanism,
not merely on a general preference for reuse.

### Verification

Assume source inspection established that
the new operation participated in the
existing checkout initialization flow.

Assume targeted compilation succeeded.

These findings would establish source-level
coverage and compilation within the
selected build boundary.

Actual persistence and retrieval would
still require runtime evidence.

### Manual Acceptance

No actual manual testing was performed
for this illustrative example.

Human acceptance is therefore not
established.

### Reflection

The initial understanding focused on
the apparent need for a new feature.

Investigation revealed that the application
already contained a mechanism capable
of supporting the feature.

The meaningful engineering discovery
was not simply how to store delivery
instructions.

It was understanding where customer-owned
preferences belong within the system.

### Essence

Project-specific hypothetical understanding:

- Customer preference ownership already
  exists within the application.
- Checkout consumes customer-owned data
  through established service boundaries.

Transferable engineering principle:

- A new business capability does not
  automatically require a new technical
  abstraction or persistence subsystem.
- Investigate existing ownership and
  behavior before introducing parallel
  responsibilities.

### Remaining Unknowns

Actual runtime persistence, retrieval,
and human acceptance remain unestablished.

---

# Artifact Handling

Follow applicable project AGENTS.md
for artifact resolution and ownership.

When processing a formal engineering
Request:

- Identify the original Request.
- Preserve the original Request.
- Identify the associated investigation
  documents.
- Resolve the authorized output location.
- Produce one consolidated learning
  document.
- Save it alongside the existing
  investigation documents.
- Include the applicable Knowledge
  Context Audit.

When project instructions designate
the corresponding Response as the
learning document, write the complete
learning document into that Response.

When project instructions require a
separate learning document, preserve
the required Response and create the
authorized learning artifact.

Do not create competing copies without
an established project convention.

Do not modify:

- Application source.
- Original Request.
- Historical investigation artifacts.
- Historical execution transcripts.
- Engineering Memory.
- Project Memory.
- Project Knowledge.
- Project instructions.
- Reusable engineering skills.

Respect explicit restrictions on
artifact writing.

Before concluding, confirm that the
required output was successfully written.

---

# Knowledge Context Audit

When required by project instructions,
record the actual knowledge consumed.

Applicable sources may include:

- Project AGENTS.md.
- Invoked skill.
- Current Request.
- Original Requirement.
- Clarification Reports.
- Trace Reports.
- Implementation Reports.
- Verification Reports.
- Manual testing evidence.
- Execution transcripts.
- Relevant Engineering Memories.
- Relevant Project Memory.
- Other supporting evidence.

Identify material unavailable context.

Do not claim consumption that did not
occur.

---

# Completion Criteria

Document Learning is complete when:

- The original engineering objective
  is preserved.
- Relevant investigation documents
  have been consumed.
- The meaningful engineering journey
  is understandable.
- Material assumptions are preserved.
- Important discoveries are explained.
- Dead ends are preserved where useful.
- Changes in understanding are visible.
- Engineering decisions are explained.
- Architectural discoveries are preserved.
- Verification evidence is accurately
  represented.
- Actual acceptance observations are
  distinguished from planned testing.
- Important risks are recorded.
- Reusable knowledge is extracted.
- Remaining uncertainty is preserved.
- Supporting references are available.
- One consolidated learning document
  has been produced.
- Original engineering artifacts remain
  preserved.

Document Learning does not require the
underlying engineering activity to have
succeeded.

It requires the learning document to
accurately represent what was established.

---

# Recommended Next Activity

When durable technical knowledge has
been established, recommend Engineering
Memory maintenance.

Explain briefly what knowledge may be
valuable for future engineering execution.

Do not automatically update Engineering
Memory.

When no additional knowledge maintenance
is justified, conclude the current activity.

---

# Final Principle

Preserve understanding.

Preserve reasoning.

Preserve assumptions.

Preserve discoveries.

Preserve meaningful dead ends.

Explain why understanding changed.

Distinguish evidence from uncertainty.

Extract knowledge that remains useful
after the engineering task has ended.

Documentation should not merely record
that work was completed.

It should make future engineering work
better informed.
