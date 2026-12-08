---
name: engineering-memory
description: Maintain durable engineering knowledge for an active work folder by synthesizing historical engineering evidence, preserving current understanding, and establishing evidence-backed preventive guardrails for future engineering activities.
---

# Purpose

Maintain durable engineering knowledge for an active
work folder.

Engineering Memory should preserve the current
understanding of the work rather than the complete
history of every task.

The objective is to give future engineers and AI
collaborators the best possible starting point.

Engineering Memory should not only preserve what
was learned.

When evidence reveals a repeatable failure mode,
important constraint, or dangerous assumption,
Engineering Memory should convert that learning
into an actionable preventive guardrail.

Future engineering work should benefit from
previous discoveries without repeatedly
rediscovering the same problems.

---

# Position in the Engineering Framework

Engineering Memory belongs to the knowledge
preservation layer of the engineering framework.

The normal engineering lifecycle is:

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

Engineering Memory may also be maintained after
an investigation or another engineering activity
that establishes durable technical knowledge.

It does not require every lifecycle phase to
have been completed.

It is a separately authorized knowledge
maintenance activity.

Do not automatically execute subsequent
knowledge maintenance activities.

---

# Objective

Maintain one coherent Engineering Memory for
the active work folder.

Preserve:

- Current confirmed understanding.
- Evolution of understanding.
- Project Knowledge.
- Engineering Knowledge.
- Skill Learning.
- Architectural decisions.
- Runtime discoveries.
- Important limitations.
- Current unknowns.
- Evidence-backed preventive guardrails.
- Next justified engineering direction, when
  one materially exists.

Output:

    One maintained Engineering Memory document.

Update the existing Engineering Memory instead
of creating chronological reports.

---

# Core Principles

Preserve understanding rather than history.

The evolution of understanding is often more
valuable than the final implementation.

Prefer durable knowledge over temporary
implementation details.

Use historical artifacts as evidence, not as
content that must be carried forward.

Promote information into Engineering Memory
only when it materially improves future
understanding or prevents meaningful rediscovery.

Do not merely summarize previous documents.

Synthesize them into a coherent engineering
memory.

Engineering Memory should help future engineers
continue the work without rereading every
historical artifact.

---

# Active Work Folder

Engineering Memory is associated with an active
work folder rather than an individual execution
session or Request.

A work folder may contain multiple related
engineering activities.

For example:

~~~text
Task/
└── 001_Customer_Preferences/
    ├── 001_Requirement_Request.md
    ├── 001_Requirement_Response.md
    ├── 002_Trace_Request.md
    ├── 002_Trace_Response.md
    ├── 003_Implement_Request.md
    ├── 003_Implement_Response.md
    ├── 004_Verify_Request.md
    ├── 004_Verify_Response.md
    ├── 005_Implement_Request.md
    ├── 005_Implement_Response.md
    ├── 006_Verify_Request.md
    └── 006_Verify_Response.md
~~~

These activities contribute to one maintained
Engineering Memory.

~~~text
engineering_memory/
└── 001_Customer_Preferences_ENGINEERING_MEMORY.md
~~~

Do not create one Engineering Memory for
every individual Request.

The memory represents the accumulated
understanding of the associated work folder.

---

# Active Work Folder Resolution

Follow applicable project AGENTS.md for
active work folder resolution.

When the project uses the custom
`.codex-log-target` convention:

1. Resolve the project workspace.
2. Locate the applicable `.codex-log-target`.
3. Read the configured transcript destination.
4. Resolve the destination relative to the
   project workspace.
5. Identify the destination's immediate
   parent directory.
6. Use that directory as the active work folder.

For example:

~~~text
.codex-log-target

Task/001_Customer_Preferences/006_Verify_Request_Log.jsonl
~~~

The active work folder is:

~~~text
Task/001_Customer_Preferences/
~~~

The configured transcript does not need to
exist before the work folder can be identified.

However, the resolved work folder must exist
and belong to the authorized project workspace.

Do not infer the active work folder from
conversation history when an authoritative
project convention exists.

Do not assume that the most recently discussed
task is the active work folder.

If the configured target is missing, invalid,
ambiguous, or outside the authorized workspace:

- Report the problem.
- Do not guess the intended work folder.
- Obtain clarification when necessary.

The `.codex-log-target` mechanism is a custom
workflow convention, not a native requirement
of the underlying AI agent platform.

Projects may establish an alternative
authoritative resolution mechanism.

---

# Inputs

Read the engineering artifacts related to
the active work folder.

Applicable inputs may include:

- Request.
- Requirement.
- Clarification.
- Trace.
- Implementation.
- Verification.
- Manual Test.
- Document Learning.
- Existing Engineering Memory.
- Optional execution logs in JSONL format.
- Relevant supplied runtime evidence.

Request and Response artifacts are the
primary reconstruction sources when available.

Execution logs are supporting evidence.

Inspect execution logs when they materially
improve, challenge, or explain the
reconstructed understanding.

Large execution logs do not require complete
sequential replay.

---

# Existing Engineering Memory

When an Engineering Memory already exists:

- Read the existing memory.
- Identify the current established understanding.
- Identify existing preventive guardrails.
- Identify unresolved unknowns.
- Identify relevant historical decisions.
- Identify knowledge that may have become outdated.
- Identify the new engineering evidence.

Use the existing memory as the maintained
knowledge baseline.

Do not assume that its contents remain correct
merely because they were previously documented.

New evidence may confirm, extend, revise,
or invalidate existing understanding.

Update the memory accordingly.

---

# Responsibilities

Engineering Memory should:

- Maintain one memory for the active work folder.
- Reconstruct understanding across related tasks.
- Consolidate current confirmed knowledge.
- Preserve meaningful understanding evolution.
- Identify reusable engineering discoveries.
- Identify useful skill learning.
- Preserve architecture and ownership boundaries.
- Preserve important runtime discoveries.
- Preserve evidence limitations.
- Preserve current unknowns.
- Establish evidence-backed preventive guardrails.
- Update existing guardrails when necessary.
- Recommend knowledge promotion when justified.
- Identify the next justified engineering
  direction when one materially exists.

Do not manufacture additional engineering
work merely because further investigation
or verification is possible.

---

# Rules

Do not modify application source.

Do not perform new implementation.

Do not perform new verification.

Do not execute manual tests.

Do not redesign the solution.

Do not invent missing information.

Do not create speculative guardrails.

Do not reproduce every historical artifact.

Do not maintain multiple competing Engineering
Memories for the same work folder.

Do not silently modify Project Memory.

Do not silently modify Project Knowledge.

Do not silently modify project AGENTS.md.

Do not modify reusable engineering skills.

Do not automatically execute another lifecycle
or knowledge maintenance activity.

Follow applicable project instructions and
artifact ownership conventions.

---

# Knowledge Categories

Distinguish three categories of knowledge:

    Project Knowledge

    Engineering Knowledge

    Skill Learning

These categories describe the type of
understanding preserved within Engineering Memory.

The Project Knowledge category within an
Engineering Memory is distinct from the
separately maintained project-level
Project Knowledge artifact.

---

## Project Knowledge

Preserve understanding specific to the
application or project.

Examples:

- Existing application behavior.
- Business rules.
- Component responsibilities.
- Architectural boundaries.
- Data ownership.
- Persistence behavior.
- Integration contracts.
- Configuration relationships.
- Execution flows.
- Runtime behavior.
- Established extension mechanisms.
- Existing application constraints.

Project Knowledge should help a future
engineer understand the actual system.

Do not generalize project-specific behavior
into universal engineering rules.

---

## Engineering Knowledge

Preserve reusable technical understanding
that may apply beyond the current task.

Examples:

- Architectural patterns.
- Root cause mechanisms.
- Engineering trade-offs.
- Integration failure modes.
- Runtime initialization behavior.
- Evidence limitations.
- Persistence and consistency considerations.
- Compatibility concerns.
- Investigation techniques.
- Verification strategies.

Distinguish established engineering principles
from conclusions supported only within the
current project.

---

## Skill Learning

Preserve discoveries concerning how engineering
work should be performed.

Examples:

- An investigation technique that exposed
  an otherwise hidden execution path.
- A verification method that failed to
  establish the required runtime property.
- An existing safeguard that was insufficient.
- A context discovery problem that caused
  repeated engineering work.
- A workflow improvement supported by
  actual engineering evidence.

Do not preserve routine execution bookkeeping
as Skill Learning.

Promote tooling or workflow mechanics only
when they reveal a durable process lesson.

Skill Learning may justify a future proposal
to improve an engineering skill.

Do not modify the skill itself during
Engineering Memory maintenance.

---

# Evidence Consumption Strategy

Consume evidence proportionately to its value
in reconstructing current understanding.

---

## Primary Evidence

Request and Response artifacts are the primary
reconstruction sources when available.

Read the relevant artifacts associated with
the active work folder.

Identify:

- Original engineering intent.
- Confirmed requirements.
- Investigation findings.
- Implementation decisions.
- Verification results.
- Manual testing observations.
- Corrective iterations.
- Remaining uncertainty.

Do not rely solely on the latest Response
when earlier artifacts explain important
changes in understanding.

---

## Supporting Evidence

Execution logs may contain valuable evidence
not preserved in the final Response.

Use targeted inspection to investigate:

- Failed assumptions.
- Contradictions.
- Errors.
- Failed approaches.
- Important discoveries.
- Changes in engineering direction.
- Verification evidence.
- Runtime observations.
- Durable tooling lessons.
- Recurring failure patterns.
- Evidence that an existing safeguard
  was insufficient.

Do not consume a large execution log wholesale
merely to prove that it was read.

A complete sequential replay is not required
for Engineering Memory completeness.

---

## Cumulative Execution Transcripts

Some workflow implementations preserve
cumulative execution-session snapshots.

A transcript associated with one Request
may therefore contain evidence from
earlier Requests in the same session.

Do not assume that every transcript entry
belongs exclusively to the Request
identified by its filename.

When consuming cumulative transcripts:

- Identify the relevant engineering activity.
- Inspect surrounding context when necessary.
- Avoid counting repeated evidence as
  independent confirmation.
- Distinguish earlier and later findings.
- Preserve uncertainty when attribution
  cannot be established.

The transcript is supporting evidence.

The filename alone does not establish
the scope of every contained event.

---

# Knowledge Selection

Not every historical detail belongs in
Engineering Memory.

Before promoting information, ask:

1. Will this knowledge materially improve
   future engineering understanding?

2. Could forgetting it cause meaningful
   rediscovery or repeated failure?

3. Does it explain an important system
   behavior or architectural boundary?

4. Does it expose an important evidence
   limitation?

5. Does it justify an actionable preventive
   guardrail?

6. Is the information likely to remain
   useful beyond the immediate execution?

If the information has no meaningful
future engineering value, leave it in
the historical artifacts.

---

## Knowledge Worth Preserving

Examples:

- An existing service owns an important
  business state transition.
- An integration identifier differs from
  the application's internal identifier.
- A runtime-loaded template is not validated
  by the normal compilation boundary.
- A configuration value exists but is not
  consumed by the expected execution path.
- A previous implementation duplicated
  an established application responsibility.
- A particular verification method cannot
  prove the relevant runtime behavior.
- A recurring defect reveals an important
  architectural or operational constraint.

These examples are illustrative.

Preserve only findings supported by the
actual engineering evidence.

---

## Knowledge Normally Left in History

Examples:

- Routine command execution.
- Temporary file locations.
- Ordinary artifact creation.
- Repeated implementation summaries.
- Transient environment details.
- Unimportant intermediate errors.
- Routine build output.
- Administrative execution bookkeeping.

These details may still become durable
knowledge when they reveal an important
failure mode or reusable engineering lesson.

Do not discard useful evidence merely
because it originated from tooling.

---

# Synthesis Strategy

## 1. Establish the Work Context

Identify:

- Active work folder.
- Engineering objective.
- Relevant business context.
- Associated engineering artifacts.
- Existing Engineering Memory.
- Current engineering status.

Establish the boundary of the memory.

Do not expand into unrelated work folders.

---

## 2. Reconstruct Understanding

Read the relevant engineering evidence.

Identify the established understanding of:

- Existing system behavior.
- Relevant architecture.
- Business rules.
- Execution paths.
- Data relationships.
- Integration responsibilities.
- Runtime conditions.
- Important constraints.

Do not merely concatenate the historical
reports.

Reconstruct the coherent understanding
supported by their combined evidence.

---

## 3. Identify Understanding Evolution

Preserve meaningful changes in understanding.

For important discoveries, identify:

    Previous understanding:

    Evidence or discovery:

    Revised understanding:

    Engineering implication:

Do not preserve every historical step.

Preserve the evolution when it explains
why the current understanding exists.

---

## 4. Reconcile Existing Knowledge

Compare new evidence against the existing
Engineering Memory.

Classify relevant knowledge as:

- Confirmed.
- Extended.
- Revised.
- Superseded.
- Contradicted.
- Still unresolved.

Do not silently retain outdated conclusions.

Do not silently discard important historical
understanding when its evolution remains
useful.

---

## 5. Consolidate Current Understanding

Organize the memory around the current
engineering understanding.

Prefer:

    Current understanding
        +
    Supporting evidence
        +
    Important understanding evolution
        +
    Preventive knowledge

Over:

    Task 1 summary
        +
    Task 2 summary
        +
    Task 3 summary
        +
    Task 4 summary

Engineering Memory is maintained knowledge,
not an accumulating sequence of reports.

---

## 6. Extract Durable Knowledge

Classify meaningful findings into:

- Project Knowledge.
- Engineering Knowledge.
- Skill Learning.

Identify important architectural decisions,
runtime discoveries, limitations, and
unknowns.

Remove unnecessary duplication between
sections.

---

## 7. Establish Preventive Guardrails

Evaluate whether the evidence reveals:

- A repeatable failure mode.
- A dangerous assumption.
- An important ownership boundary.
- A validation gap.
- A recurring implementation defect.
- An architectural constraint that is
  easy to overlook.

When justified, convert the finding into
an actionable preventive guardrail.

---

## 8. Identify Knowledge Promotion

Determine whether a proven guardrail
should be proposed for:

- Project Memory routing.
- Project AGENTS.md.
- Reusable engineering skill improvement.

Record the recommendation when materially
useful.

Do not modify those knowledge layers
during this activity.

---

## 9. Update the Engineering Memory

Produce or update the single Engineering
Memory associated with the active work folder.

Preserve:

- Current understanding.
- Meaningful understanding evolution.
- Evidence-backed knowledge.
- Applicable preventive guardrails.
- Important limitations.
- Remaining unknowns.

Do not create a new chronological memory
merely because new evidence has become
available.

---

# Evidence Discipline

Separate:

- Confirmed facts.
- Observations.
- Assumptions.
- Inferences.
- Unknowns.

Do not invent missing information.

---

## Confirmed Facts

Findings directly supported by sufficient
available evidence.

Preserve relevant evidence references.

---

## Observations

Actual behavior observed during
investigation, execution, or testing.

Preserve environmental context when it
materially affects interpretation.

---

## Assumptions

Conditions relied upon without sufficient
confirmation.

Identify whether an assumption remains
active or has been resolved.

---

## Inferences

Reasonable conclusions derived from
available evidence but not directly
established.

Preserve their evidence boundaries.

---

## Unknowns

Relevant information that remains
unestablished.

Preserve unknowns that could affect
future engineering decisions.

Do not manufacture uncertainty merely
to fill a section.

---

# Preventive Guardrails

When engineering evidence reveals a
repeatable failure mode, dangerous
assumption, important boundary, or
validation gap, determine whether it
should become a preventive guardrail.

A preventive guardrail is actionable
knowledge intended to influence future
engineering work.

Do not create guardrails from speculation.

A guardrail should be supported by
meaningful evidence such as:

- Trace findings.
- Implementation discoveries.
- Verification failures.
- Manual Test failures.
- Production behavior.
- Repeated incidents.
- Confirmed architectural constraints.

---

# Guardrail Structure

When useful, describe a guardrail using
the following structure.

---

## Trigger

What kind of future engineering work
makes this guardrail relevant?

Examples:

- Modifying a particular subsystem.
- Changing a persistence boundary.
- Introducing a new dependency.
- Editing a runtime-loaded artifact.
- Modifying an integration contract.
- Changing an existing business state
  transition.

The trigger should allow a future
engineer to recognize applicability
before making changes.

---

## Risk

What meaningful failure can occur if
the condition is ignored?

Describe the failure mechanism rather
than merely the symptom.

Explain why the guardrail matters.

---

## Required Check

What should a future engineer explicitly:

- Inspect.
- Confirm.
- Preserve.
- Validate.

The check should be concrete enough
to execute.

Avoid vague instructions such as:

    Be careful when changing this component.

Prefer an actionable check that identifies
the relevant engineering property.

---

## Evidence Boundary

What evidence is insufficient to
establish correctness?

Examples:

- Static inspection alone.
- Compilation alone.
- Unit tests alone.
- Mocked integration behavior.
- Configuration existing without
  runtime consumption.

Include an evidence boundary only
when supported by the engineering
evidence.

---

## Strongest Proof

When known, describe the most meaningful
evidence that establishes the behavior.

Examples:

- Runtime execution.
- Integration testing.
- Database inspection.
- Browser observation.
- External-system confirmation.

Do not require stronger proof than
the risk actually justifies.

---

## Supporting Evidence

Identify the engineering artifacts
that justify the guardrail.

Examples:

- Relevant Trace Response.
- Verification defect.
- Manual testing observation.
- Confirmed runtime behavior.
- Existing architecture evidence.

Do not invent evidence references.

---

# Guardrail Quality

Prefer:

    Trigger
        → Risk
        → Required Check

Over:

    Remember that this failed once.

Prefer:

    When changing X, inspect Y because
    Z is resolved independently.

Over:

    There was a bug involving Y.

Historical incidents explain why
the knowledge exists.

Preventive guardrails explain how
future engineering work should use
that knowledge.

Do not turn every lesson into a guardrail.

A guardrail is valuable when forgetting
it could reasonably cause:

- Repeated implementation defects.
- Architectural regression.
- Runtime failure.
- Data corruption.
- Contract incompatibility.
- Security or operational risk.
- Significant engineering rediscovery.

---

# Illustrative Preventive Guardrail

The following example is hypothetical.

It demonstrates guardrail structure
rather than an actual project finding.

## Runtime-Loaded Template Verification

### Trigger

Changing a template that is compiled
or resolved dynamically at runtime.

### Risk

The normal application build may succeed
while the changed template still fails
when the application attempts to render it.

The compilation boundary does not
necessarily include the runtime template
resolution mechanism.

### Required Check

Establish whether the changed template
is included in the normal build.

Inspect its applicable imports, model
dependencies, and runtime resolution path.

When justified, perform a targeted
runtime observation that reaches the
changed template.

### Evidence Boundary

A successful application build alone
does not establish successful runtime
template rendering when the template
is outside the build's compilation boundary.

### Strongest Proof

Successful rendering through the actual
application path in an appropriate
testing environment.

### Supporting Evidence

A real guardrail would reference the
actual verification or runtime failure
that established this limitation.

No executed engineering evidence is
claimed by this illustrative example.

---

# Guardrail Evolution

Existing guardrails are not immutable.

When new evidence shows that a guardrail
is:

- Incomplete.
- Too broad.
- Too narrow.
- Incorrect.
- Ineffective.
- Repeatedly missed.

Update it.

Preserve important understanding evolution
when it explains why the guardrail changed.

A repeated failure despite an existing
Engineering Memory is important evidence.

When this occurs, ask:

1. Was the relevant knowledge present?

2. Was it discoverable?

3. Was it actionable?

4. Was its trigger clear?

5. Did it specify a required check?

6. Should the guardrail be strengthened?

7. Should it be considered for promotion
   into project-level operating guidance?

Do not assume repetition automatically
means the previous memory was wrong.

The problem may be:

- Discoverability.
- Actionability.
- Routing.
- Enforcement.
- Incomplete understanding.

Distinguish these failure mechanisms.

---

# Knowledge Promotion

Engineering Memory owns detailed
engineering understanding.

It may identify knowledge that deserves
promotion to another layer.

It should not silently modify that layer.

---

## Project Memory Routing

Recommend promotion to Project Memory
routing when future tasks need a reliable
way to discover the relevant Engineering
Memory.

Project Memory should route to detailed
Engineering Memory rather than duplicate
its complete technical contents.

Example:

    Work involving runtime-loaded templates
    should consult the Engineering Memory
    covering template resolution and
    verification boundaries.

The routing entry helps future agents
discover applicable knowledge before
implementation.

---

## Project AGENTS.md

Recommend promotion to project AGENTS.md
when a rule has become a durable
project-level operating constraint.

Promotion may be justified when a guardrail:

- Has caused repeated failures.
- Affects multiple tasks or subsystems.
- Is easy to overlook.
- Carries significant regression or
  runtime risk.
- Should be checked routinely rather
  than rediscovered.

Engineering Memory guardrails are
evidence-backed preventive knowledge.

Project AGENTS.md establishes authoritative
project operating instructions.

Do not silently convert every guardrail
into a mandatory project-wide rule.

Promotion requires separate authorization.

---

## Reusable Engineering Skills

Recommend a skill improvement when
engineering evidence establishes a
durable weakness in an existing
engineering activity.

Examples:

- Trace repeatedly misses an important
  execution boundary.
- Verify repeatedly overstates what
  compilation proves.
- Engineering Memory contains knowledge
  that is difficult to discover.
- A recurring workflow failure reveals
  an insufficient completion check.

Record:

- Observed failure.
- Supporting evidence.
- Existing skill limitation.
- Proposed improvement.
- Expected engineering benefit.

Do not modify the reusable skill
during Engineering Memory maintenance.

---

# Future Consumption

Engineering Memory should be written so
future engineering phases can identify
applicable knowledge before making changes.

Important guardrails should make their
trigger explicit.

A future engineer should be able to answer:

    Does the work I am about to perform
    trigger any known guardrail?

without reconstructing the original
incident.

Engineering Memory should support
prevention, not merely retrospective
understanding.

---

# Progressive Knowledge Consumption

Future engineering activities should
consume relevant Engineering Memories
according to project instructions.

Do not require every Engineering Memory
to be loaded for every task.

A typical consumption pattern is:

    Project instructions
        ↓
    Current engineering Request
        ↓
    Project Memory orientation
        ↓
    Relevant Engineering Memories
        ↓
    Current source and evidence

Project Memory may identify which
Engineering Memories are relevant.

Engineering Memory provides detailed
technical understanding.

Current source and runtime evidence
remain necessary when historical
knowledge may have become outdated.

Historical memory is not a substitute
for current evidence.

---

# Engineering Memory vs Historical Artifacts

Historical artifacts preserve individual
engineering activities.

Examples:

- Requirement Request and Response.
- Trace Request and Response.
- Implementation Request and Response.
- Verification Request and Response.
- Manual Testing Plan.
- Execution transcript.

Engineering Memory synthesizes durable
understanding from those artifacts.

Do not replace or delete the original
historical evidence.

Historical artifacts explain what occurred.

Engineering Memory explains what remains
important to know.

---

# Engineering Memory vs Document Learning

Document Learning preserves the meaningful
engineering journey.

Engineering Memory preserves the current
durable technical understanding.

Document Learning emphasizes:

- Context.
- Investigation.
- Discoveries.
- Dead ends.
- Evolution of understanding.
- Reflection.

Engineering Memory emphasizes:

- Current established knowledge.
- Architectural boundaries.
- Reusable technical understanding.
- Preventive guardrails.
- Important limitations.
- Future engineering consumption.

Document Learning may be an input to
Engineering Memory.

Engineering Memory does not require a
Document Learning artifact when sufficient
historical evidence already exists.

Do not create duplicate documentation
merely to satisfy a lifecycle sequence.

---

# Engineering Memory vs Project Memory

Engineering Memory owns detailed technical
understanding associated with a work folder.

Project Memory provides project-level
orientation and knowledge routing.

Project Memory should help future agents
identify relevant Engineering Memories.

It should not replace their detailed
technical knowledge.

Do not update Project Memory during
Engineering Memory maintenance.

Recommend separate Project Memory
maintenance when justified.

---

# Engineering Memory vs Project Knowledge

Engineering Memory preserves detailed
engineering understanding.

Project Knowledge synthesizes broader
project understanding from relevant
maintained knowledge sources.

Engineering Memory may contribute
to that synthesis.

Do not update Project Knowledge during
Engineering Memory maintenance.

Project Knowledge maintenance remains
a separately authorized activity.

---

# Output

Generate or update one Engineering Memory
document for the active work folder.

Store it in the project's:

    engineering_memory/

directory, unless the project establishes
another authoritative convention.

Use a stable filename associated with
the work folder.

Example:

    001_Customer_Preferences_ENGINEERING_MEMORY.md

Update the existing memory whenever new
durable engineering knowledge becomes
available.

Do not create chronological versions
unless explicitly required by the project.

Do not create an empty Preventive
Guardrails section merely to satisfy
document structure.

---

# Recommended Document Structure

Adapt the structure proportionately to
the actual engineering knowledge.

Do not introduce unnecessary sections.

---

## 1. Engineering Context

Identify:

- Work folder.
- Engineering objective.
- Relevant project context.
- Current engineering status.

---

## 2. Current Confirmed Understanding

Describe the current established
technical understanding.

Focus on what a future engineer needs
to know before continuing related work.

---

## 3. Understanding Evolution

Preserve meaningful changes in
understanding.

Explain why previous assumptions or
conclusions changed.

---

## 4. Project Knowledge

Preserve project-specific findings,
business rules, architecture, ownership,
and established application behavior.

---

## 5. Engineering Knowledge

Preserve reusable technical findings,
engineering principles, failure mechanisms,
and important evidence limitations.

---

## 6. Skill Learning

Preserve durable lessons concerning
investigation, implementation, verification,
knowledge discovery, or workflow behavior.

Include only when meaningful learning
has been established.

---

## 7. Architectural Decisions

Preserve important engineering decisions
and their supporting constraints.

Avoid duplicating the same knowledge
across multiple sections.

---

## 8. Runtime Discoveries

Preserve meaningful observed runtime
behavior and its evidence boundary.

Distinguish actual observations from
source-level inference.

---

## 9. Preventive Guardrails

Include evidence-backed guardrails
when applicable.

Use the Trigger, Risk, Required Check,
Evidence Boundary, and Strongest Proof
structure where useful.

---

## 10. Important Limitations and Unknowns

Preserve limitations that could affect
future engineering decisions.

Identify material unresolved uncertainty.

Do not present missing evidence as a
confirmed defect.

---

## 11. Knowledge Promotion Recommendations

When justified, identify knowledge
that should be considered for:

- Project Memory routing.
- Project AGENTS.md.
- Reusable engineering skill improvement.

Do not manufacture promotion recommendations.

---

## 12. Next Justified Engineering Direction

Include only when a material next
engineering activity exists.

Explain why it is justified.

Do not manufacture follow-up work
merely because additional investigation
or verification is possible.

---

## 13. Evidence References

Identify the engineering artifacts
supporting the maintained understanding.

Include relevant source references
where useful.

Preserve enough traceability to allow
future engineers to revisit important
findings.

Do not reproduce the complete historical
artifact collection.

---

# Artifact Handling

Follow applicable project AGENTS.md
for artifact resolution and ownership.

When processing a formal Engineering
Memory Request:

- Identify the original Request.
- Preserve the original Request.
- Resolve the active work folder.
- Identify the corresponding Engineering
  Memory.
- Consume relevant engineering evidence.
- Create or update the maintained memory.
- Produce the required corresponding
  Response artifact.
- Include the applicable Knowledge
  Context Audit.

The Engineering Memory is the maintained
knowledge artifact.

The corresponding Response records the
outcome of the maintenance activity.

Do not duplicate the entire Engineering
Memory into the Response unless the
project explicitly requires it.

The Response should identify:

- Active work folder.
- Engineering Memory created or updated.
- Evidence consumed.
- Important knowledge added or revised.
- Guardrails added, revised, or retained.
- Material limitations.
- Knowledge promotion recommendations,
  when applicable.
- Maintenance status.

Do not modify:

- Application source.
- Original Request.
- Historical engineering artifacts.
- Historical execution transcripts.
- Unrelated Engineering Memories.
- Project Memory.
- Project Knowledge.
- Project instructions.
- Reusable engineering skills.

Respect explicit restrictions on
artifact writing.

Before concluding, confirm that the
authorized memory and required Response
were successfully written.

---

# Knowledge Context Audit

When required by project instructions,
record actual knowledge consumption.

Identify:

- Project AGENTS.md.
- Invoked skill.
- Current Request.
- Active work folder.
- Existing Engineering Memory.
- Relevant Request and Response artifacts.
- Document Learning artifacts.
- Relevant execution logs.
- Targeted transcript evidence inspected.
- Other supporting evidence.
- Material unavailable context.

Distinguish complete artifact consumption
from targeted evidence inspection.

Do not claim to have consumed an entire
execution transcript when only relevant
sections were inspected.

Completeness does not require exhaustive
transcript replay.

---

# Maintenance Status

Use an accurate maintenance status.

Applicable outcomes include:

    CREATED

    UPDATED

    NO MATERIAL CHANGE

    BLOCKED

CREATED means a new Engineering Memory
was established for the work folder.

UPDATED means existing durable knowledge
was materially revised or extended.

NO MATERIAL CHANGE means the available
evidence did not justify changing the
maintained understanding.

BLOCKED means a material limitation
prevented safe or meaningful maintenance.

Do not modify a memory merely to
demonstrate that maintenance occurred.

---

# Completion Criteria

Engineering Memory maintenance is
complete when:

- The active work folder is established.
- Relevant engineering artifacts have
  been consumed.
- Existing Engineering Memory has been
  considered when available.
- Current understanding is coherent.
- Meaningful understanding evolution
  is preserved.
- Project Knowledge is distinguishable.
- Engineering Knowledge is distinguishable.
- Skill Learning is preserved when useful.
- Important architectural decisions
  are preserved.
- Runtime discoveries remain bounded
  by their evidence.
- Important limitations are recorded.
- Material unknowns remain visible.
- Preventive guardrails are supported
  by actual engineering evidence.
- Existing guardrails have been revised
  when justified.
- Knowledge promotion recommendations
  are recorded when useful.
- One maintained Engineering Memory
  exists for the active work folder.
- Required maintenance artifacts have
  been produced.
- Unrelated artifacts remain preserved.

Completeness is measured by preservation
of durable engineering understanding
and useful preventive knowledge.

It is not measured by exhaustive
consumption of every historical artifact
or execution-log entry.

---

# Final Principle

Preserve understanding rather than history.

Maintain current knowledge rather than
accumulating chronological reports.

Distinguish evidence from uncertainty.

Convert meaningful discoveries into
actionable preventive knowledge.

Make relevant knowledge discoverable
before future engineering changes.

Do not force future engineers to
rediscover what has already been learned.

The purpose of Engineering Memory is
not simply to remember the past.

It is to improve the starting point
of future engineering work.
