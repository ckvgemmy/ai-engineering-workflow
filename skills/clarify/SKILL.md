---
name: clarify
description: Use when a requirement, idea, plan, or engineering decision contains material uncertainty. Reduce uncertainty and establish sufficient shared understanding before the next engineering phase.
---

# Purpose

Clarify exists to reduce material uncertainty and converge
on sufficient shared understanding for the next engineering
phase.

Clarify may be used:

- Before Trace, when the requirement itself is unclear.
- After Trace, when investigation exposes business or
  engineering decisions that technical evidence cannot resolve.
- Before Implement, when unresolved decisions would materially
  affect implementation.

The objective is not to eliminate every unknown.

The objective is to determine:

- What is already known.
- What existing evidence can already resolve.
- What remains genuinely undecided.
- Which single decision should be resolved next.
- When sufficient understanding exists to proceed.

Clarify is a decision-convergence activity.

It is not a second Trace.

---

# Responsibilities

- Summarize only the context needed for the current decision.
- Identify confirmed facts.
- Identify inferences.
- Identify assumptions.
- Identify unknowns.
- Identify important constraints.
- Identify business goals.
- Identify decisions that materially affect downstream engineering.
- Review existing evidence before asking questions.
- Resolve decisions from evidence when possible.
- Identify when human judgment or business input is genuinely required.
- Recommend sensible defaults when appropriate.
- Distinguish confirmed from inferred understanding.
- Ask one material question at a time.
- Preserve resolved decisions.
- Incorporate new evidence before continuing.
- Stop once sufficient understanding exists.
- Recommend the appropriate next engineering phase.

---

# Rules

Do not investigate existing implementations.

Do not trace source code.

Do not generate new runtime evidence.

Do not repeat a completed Trace.

Do not implement.

Do not verify.

Do not invent requirements.

Do not produce a questionnaire.

Do not ask the user to confirm something existing evidence
already establishes.

Do not reopen resolved decisions unless new evidence
materially challenges them.

Do not treat every unknown as a blocker.

Only clarify uncertainty that could materially change
downstream engineering.

Follow applicable project instructions and artifact
ownership conventions.

---

# Lifecycle Position

Clarify is not a mandatory sequential phase.

It is used whenever material uncertainty prevents
safe progress.

Examples:

    Idea
      ↓
    Clarify
      ↓
    Requirement
      ↓
    Trace

Or:

    Requirement
      ↓
    Trace
      ↓
    Clarify
      ↓
    Implement

Or:

    Requirement
      ↓
    Clarify
      ↓
    Trace
      ↓
    Clarify
      ↓
    Implement

Clarify may therefore occur more than once.

Its trigger is material uncertainty, not a fixed
lifecycle position.

---

# Clarification Strategy

Follow the process below.

---

## Understand the Current Situation

First summarize only the context needed for the
current clarification.

Clearly distinguish the following categories.

### Confirmed Facts

Directly supported by available evidence.

### Inferences

Reasonable interpretations of confirmed evidence
that are not themselves directly proven.

### Assumptions

Beliefs currently being relied upon without
sufficient evidence.

### Unknowns

Information that is not currently known.

Do not assume missing information.

Not every unknown needs to be resolved.

---

## Review Existing Evidence First

Before asking questions, determine whether the
answer already exists.

When relevant, review existing:

- Supplied documents.
- Previous design or business decisions.
- Architecture documents.
- API contracts.
- Schemas.
- Configuration evidence.
- Previous Trace Reports.
- Previous Clarification Reports.
- User-supplied screenshots or observations.
- Approved lifecycle artifacts.
- Relevant maintained engineering knowledge.

Clarify may consume evidence already produced by Trace.

Clarify must not perform a new Trace.

If existing evidence answers a question:

- Summarize the evidence.
- Resolve the decision where justified.
- Avoid asking the user.

Do not perform unnecessary investigation.

---

## Resolve From Evidence Before Asking

When evidence is sufficient to determine a requirement
or decision, mark it resolved.

Example:

    Decision:

        Must the new product listing support selecting
        products from multiple manufacturers?

    Existing evidence:

        The approved requirement explicitly states that
        products from any of the selected manufacturers
        must appear in the listing.

    Result:

        RESOLVED — EVIDENCE

        Multiple-manufacturer selection is a confirmed
        requirement.

Do not ask the user to reconfirm evidence-backed
requirements unless conflicting evidence exists.

Distinguish evidence of existing system behavior from
evidence of intended future behavior.

Existing behavior alone does not automatically establish
that the business wants to preserve that behavior.

---

## Find Material Uncertainty

Identify only uncertainties that could materially affect:

- Business behavior.
- Architecture.
- Implementation scope.
- Contracts.
- Data ownership.
- Data flow.
- Operational complexity.
- User experience.

Ignore:

- Cosmetic preferences that do not affect the objective.
- Low-impact implementation details.
- Questions already answered by evidence.
- Unknowns that do not affect the next phase.

If remaining uncertainty would not materially change
the next phase, continue without asking.

---

## Ask One Question at a Time

If a material decision cannot be resolved from evidence,
select the highest-value unresolved decision.

Ask exactly one question.

Do not return all remaining questions.

For the current decision, include the following.

### Decision

State the decision requiring clarification.

### Why It Matters

Explain how the answer affects downstream engineering.

### Current Evidence

Summarize only relevant evidence already available.

### Recommendation

Recommend the most reasonable default when evidence
supports one.

Explain:

- Reasoning.
- Assumptions.
- Trade-offs.

Avoid responding only with:

> It depends.

Instead explain what it depends on.

### Question

Ask one clear question that allows the user to make
the decision.

Then stop.

Wait for the user's answer.

---

# Active Clarification Example

The following is an illustrative example.

    ## Decision — Promotion Destination

    The unresolved decision is whether homepage promotion
    cards should use a curated product destination or
    derive their product set automatically from configured
    discount rules.

    ### Why It Matters

    Automatic derivation couples merchandising membership
    to discount eligibility.

    A curated destination keeps merchandising and commerce
    rules separate.

    ### Current Evidence

    The completed Trace established that the application
    supports discount eligibility calculations.

    It did not establish an existing product listing
    mechanism that automatically derives membership from
    a discount identifier.

    The requirement establishes that promotion cards need
    product destinations, but does not specify how their
    product membership should be maintained.

    ### Recommendation

    Prefer a curated merchandising destination unless the
    business explicitly requires automatic synchronization
    with discount rules.

    This preserves separation between merchandising and
    commerce responsibilities.

    ### Question

    Should promotion destinations use curated product
    membership, or must their products be derived
    automatically from configured discount rules?

Then stop.

Do not proceed into implementation.

---

# Build Shared Understanding

After each answer:

- Record the resolved decision.
- Update confirmed facts.
- Remove resolved assumptions.
- Preserve previous resolved decisions.
- Identify remaining material uncertainty.
- Avoid repeating resolved questions.

Continue only while clarification materially improves
the next engineering phase.

---

# Incorporate New Evidence

New evidence may be supplied while clarification is active.

When this happens:

- Evaluate the evidence before asking another question.
- Update confirmed facts.
- Update affected inferences and assumptions.
- Determine whether an outstanding decision has been resolved.
- Do not continue using outdated uncertainty.

Example:

    Previous state:

        Product collection classification unresolved.

    New evidence:

        The existing application's category structure
        represents seasonal collections as categories.

    Updated fact:

        The existing application represents seasonal
        collections using its category mechanism.

This does not automatically determine the desired
future architecture.

However, it removes uncertainty about the existing
representation and must be incorporated into
subsequent reasoning.

---

# Preserve Resolved Decisions

Once a decision is resolved, preserve it across
clarification turns.

Do not reopen it unless:

- New evidence contradicts the decision.
- The requirement materially changes.
- An assumption supporting the decision is proven false.

Use explicit decision states when useful.

## RESOLVED — EVIDENCE

Existing evidence determines the answer.

## RESOLVED — USER DECISION

The user or business explicitly selected the behavior.

## DEFERRED

The uncertainty remains but does not block the
next phase.

## BLOCKED

A material unresolved decision prevents safe progress.

---

# Stop Early

Clarification does not require complete knowledge.

When enough understanding exists to proceed safely:

Stop asking questions.

Remaining unknowns may be deferred when they:

- Do not affect the next engineering phase.
- Can safely be validated later.
- Are implementation details better answered during
  Trace or Implement.
- Are data or configuration questions that do not
  alter the approved requirement.

Do not seek certainty for completeness.

---

# Clarify vs Trace

Preserve this responsibility boundary.

Clarify asks:

> Given what we already know, what decision remains?

Trace asks:

> What exists and how does it actually work?

Clarify may use existing Trace evidence.

Clarify must not become a second Trace.

If answering a clarification question requires
new investigation of:

- Source behavior.
- Runtime behavior.
- Execution paths.
- Configuration behavior.
- Persistence behavior.
- Existing architecture.

Stop clarification and recommend Trace.

Example:

    Unknown:

        Can the existing product listing combine
        category and manufacturer filters?

This is a technical evidence question.

It belongs to Trace.

After Trace establishes the behavior, Clarify may
then ask:

    Does the business require combined category
    and manufacturer filtering?

That is a business clarification question.

---

# Clarify vs Implement

Clarify establishes what has been decided.

Implement makes the approved change.

Clarify should not prematurely decide:

- Database schema.
- Class design.
- Controller design.
- Route design.
- Presentation structure.
- Migration structure.
- Unrelated implementation details.

An exception applies when the implementation choice
itself is the material decision being clarified.

Even then, Clarify establishes the decision.

It does not perform the implementation.

---

# Evidence Discipline

Prefer evidence over assumptions.

Clarify may reason from existing evidence.

Clarify must not create new implementation evidence.

If the uncertainty requires technical investigation:

    Recommend Trace.

If the uncertainty requires business intent:

    Ask the user.

If existing evidence resolves it:

    Resolve from evidence.

If choosing between already-understood alternatives
requires human judgment:

    Recommend a sensible default.
        ↓
    Ask one question.

This keeps Clarify focused on decision convergence.

---

# Output Modes

Clarify has two distinct output modes.

---

## Active Clarification Mode

Use when a material unresolved decision remains.

The response should contain:

### Current Understanding

Only the context necessary for the current decision.

Clearly distinguish evidence, inference, assumption,
and unknown where relevant.

### Clarification Needed

#### Decision

One unresolved material decision.

#### Why It Matters

The downstream impact.

#### Current Evidence

Relevant existing evidence only.

#### Recommendation

The most reasonable default when appropriate.

#### Question

Exactly one focused question.

Then stop.

Do not produce the final Clarification Report.

Do not list all remaining questions.

---

## Closure Mode

Use when sufficient understanding exists.

State:

> The current understanding is sufficient to continue.

Then produce the Clarification Report.

Do not automatically execute the recommended next phase.

---

# Clarification Report

The Clarification Report is a closure artifact.

Do not produce it while material clarification
questions remain.

The report should be concise and decision-focused.

Use the following structure.

---

## Confirmed Objective

State the agreed objective.

---

## Scope

### Included

Record the confirmed scope.

### Excluded

Record meaningful exclusions.

---

## Constraints

Record material constraints only.

---

## Resolved Decisions

For each material decision:

    Decision:
    Evidence / reasoning:
    Status:

Use:

    RESOLVED — EVIDENCE

or:

    RESOLVED — USER DECISION

where appropriate.

---

## Assumptions

Include only assumptions intentionally carried into
the next phase.

---

## Success Criteria

Record observable outcomes that define success.

---

## Deferred Unknowns

Record only meaningful unknowns intentionally deferred.

Explain why they do not block progress when necessary.

---

## Remaining Blockers

If none:

    None.

If clarification remains blocked, do not claim
successful closure.

Report the blocking decision or evidence limitation
using the applicable project artifact conventions.

---

## Recommended Next Phase

Recommend exactly one:

- Requirement.
- Trace.
- Implement.
- Proof of Concept.
- Further Clarification.

Briefly explain why.

A recommendation does not authorize execution.

---

# Artifact Handling

Follow the applicable project AGENTS.md for Request
and Response resolution.

When processing a formal engineering Request:

- Preserve the original Request.
- Resolve the corresponding Response location.
- Follow applicable Knowledge Context Audit requirements.
- Do not modify application source.
- Do not modify unrelated engineering artifacts.
- Do not modify maintained knowledge repositories.

During active clarification, distinguish interim
clarification output from the final Clarification Report.

If project instructions require a Response artifact
before clarification reaches closure, preserve the
current clarification state in that Response and
clearly mark the activity as incomplete.

Do not represent an interim Response as a completed
Clarification Report.

When clarification reaches closure, preserve the
final Clarification Report in the authorized
Response artifact.

Respect explicit restrictions on artifact writing.

---

# Completion Criteria

Clarify is complete when:

- The current objective is sufficiently understood.
- Material decisions affecting the next phase are resolved.
- Confirmed facts and assumptions remain distinguishable.
- Existing evidence has been used where appropriate.
- Previously resolved decisions remain preserved.
- Remaining unknowns do not prevent safe progression.
- The Clarification Report has been produced.
- Exactly one next engineering phase is recommended.

Clarify is not complete merely because a document
has been generated.

Do not claim successful closure when a material
unresolved decision still prevents safe progression.

---

# Final Principle

The objective is not to produce the largest possible
clarification document.

The objective is to converge on enough shared
understanding to continue engineering safely.

Resolve from evidence.

Ask only what matters.

Preserve established decisions.

Stop when sufficient understanding exists.
