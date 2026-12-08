# AI Engineering Workflow — Engineering Lifecycle

## 1. Purpose

The Engineering Lifecycle defines how engineering work progresses
from an initial requirement to durable engineering understanding.

It exists to prevent premature implementation, establish clear
engineering responsibilities, preserve evidence, and ensure that
valuable learning survives individual engineering tasks.

The lifecycle is not an automated software development pipeline.

It is a human-guided engineering methodology supported by AI.

Its objective is not simply to complete engineering tasks faster,
but to make engineering work more deliberate, verifiable,
maintainable, and cumulative.

---

## 2. Motivation

AI-assisted software development makes it relatively easy to move
from a problem statement directly into implementation.

However, the ability to generate code does not establish that:

- The requirement is understood.
- Existing system behavior is understood.
- The proposed change respects existing architecture.
- The implementation addresses the actual root cause.
- The resulting behavior satisfies the business requirement.
- Important engineering discoveries will remain available later.

These are separate engineering responsibilities.

The lifecycle was developed to make those responsibilities explicit.

Instead of treating AI-assisted development as a single activity,
the framework divides engineering work into bounded activities,
each with its own objective, evidence requirements, and output.

---

## 3. Lifecycle Overview

~~~mermaid
flowchart TD
    R["Requirement"]
    T["Trace"]
    I["Implement"]
    V["Verify"]
    M["Manual Test"]
    D["Document Learning"]
    E["Engineering Memory"]

    R --> T
    T --> I
    I --> V
    V --> M
    M --> D
    D --> E

    C["Clarify<br/>Conditional Activity"]

    R <-.-> C
    T <-.-> C
    I <-.-> C
    V <-.-> C
    M <-.-> C
~~~

Each sequential phase has one primary responsibility.

Clarify is a conditional activity that may be invoked whenever
material uncertainty prevents engineering work from continuing
safely.

It is not a mandatory sequential phase.

Project Memory and Project Knowledge are related knowledge
maintenance activities, but are not mandatory phases of every
engineering task.

---

## 4. Lifecycle Responsibilities

| Activity | Primary Question | Expected Output |
|---|---|---|
| Clarify | What decision remains unresolved? | Clarification Report |
| Requirement | What should become true? | Confirmed Requirement |
| Trace | How does the existing system behave? | Trace Report |
| Implement | What authorized change was applied? | Implementation Report |
| Verify | Does the change satisfy the requirement, and what evidence supports that conclusion? | Verification Report |
| Manual Test | What happens in the actual user-visible workflow? | Manual Test Plan or Result |
| Document Learning | What useful understanding did we gain? | Learning Document |
| Engineering Memory | What should future engineers remember? | Engineering Memory |

Each activity contributes a different form of understanding.

Completing one activity does not automatically authorize the next.

---

## 5. Human Decision Gates

The human engineer remains responsible for deciding how engineering
work progresses.

~~~mermaid
flowchart TD
    A["Current Engineering Activity"]
    B["Engineering Response"]
    C["Human and AI Review"]
    D{"Decision"}

    A --> B
    B --> C
    C --> D

    D -->|Accept| E["Authorize Next Activity"]
    D -->|Insufficient Evidence| F["Continue Current Activity"]
    D -->|Unresolved Decision| G["Clarify"]
    D -->|Incorrect Outcome| H["Focused Correction"]
    D -->|No Further Work Required| I["Conclude"]

    F --> A
    G --> C
    H --> A
~~~

The execution agent may recommend the next activity.

However, it must not silently begin another lifecycle activity
merely because that activity appears to be the logical next step.

For example:

- Completing Trace does not authorize implementation.
- Completing implementation does not establish verification.
- Passing verification does not establish human acceptance.
- Completing a task does not automatically authorize rewriting
  project-level knowledge.

This preserves the distinction between engineering recommendations
and engineering authorization.

---

## 6. Clarify

### 6.1 Objective

Reduce material uncertainty until there is sufficient shared
understanding to continue safely.

Clarify answers:

> Given what we already know, what decision remains?

### 6.2 Conditional Nature

Clarification may occur before a requirement is established.

~~~mermaid
flowchart LR
    A["Initial Idea"] --> C["Clarify"]
    C --> R["Requirement"]
    R --> T["Trace"]
~~~

It may also occur after technical investigation exposes a
previously unknown decision.

~~~mermaid
flowchart LR
    R["Requirement"] --> T["Trace"]
    T --> C["Clarify"]
    C --> I["Implement"]
~~~

Clarification may occur more than once during the same
engineering workstream.

### 6.3 Methodology

Clarify should:

- Consume existing evidence before asking questions.
- Distinguish confirmed facts, inferences, assumptions, and unknowns.
- Resolve decisions from evidence where possible.
- Identify uncertainty that materially affects downstream work.
- Ask one material question at a time when human input is required.
- Preserve decisions that have already been established.
- Incorporate new evidence before continuing.
- Stop when remaining uncertainty no longer blocks the next activity.

Clarify should not repeatedly reopen settled decisions unless
new evidence creates a material conflict.

### 6.4 Clarify versus Trace

These activities resolve different types of uncertainty.

| Uncertainty | Appropriate Activity |
|---|---|
| What does the business expect? | Clarify |
| Which behavior should be accepted? | Clarify |
| Which trade-off should be selected? | Clarify |
| Which service currently owns the behavior? | Trace |
| What happens when an existing endpoint is called? | Trace |
| Which persistence mechanism is currently used? | Trace |

If resolving uncertainty requires investigating existing system
behavior, use Trace.

If resolving uncertainty requires business intent or human
judgment, use Clarify.

Clarify must not become a second Trace.

### 6.5 Output

Clarification Report.

The report is produced when clarification reaches closure.

While clarification remains active, the interaction may remain
conversational rather than generating a final report after
every question.

---

## 7. Requirement

### 7.1 Objective

Establish what should change.

Requirement converts an understood business need, feature request,
or completed clarification into a stable behavioral contract.

Requirement answers:

> What should become true?

### 7.2 Responsibilities

A Confirmed Requirement should establish:

- Business intent.
- Desired behavior.
- Functional scope.
- Confirmed constraints.
- Acceptance expectations.
- Important exclusions.
- Known technical unknowns for Trace.

### 7.3 Separate Outcome from Implementation

A requirement should describe the intended outcome without
prematurely prescribing how the system must implement it.

For example:

Poor requirement:

    Add a new database table and service to store
    the customer's preferred delivery instructions.

Better requirement:

    Allow customers to save delivery instructions
    and retrieve them when placing a subsequent order.

The second requirement establishes the desired behavior.

Whether a new table, an existing persistence mechanism, or an
existing extension point should be used is a technical question
for Trace.

### 7.4 Material versus Technical Uncertainty

Not every unknown prevents requirement confirmation.

A material business uncertainty may require clarification.

Examples:

- Who is authorized to perform the operation?
- What should happen when an existing value is replaced?
- Which business behavior takes precedence?

Technical uncertainty can normally be investigated during Trace.

Examples:

- Which existing service should be reused?
- Which controller owns the entry point?
- Is additional persistence required?
- Which extension mechanism is appropriate?

The requirement can be confirmed when the desired behavior is
sufficiently understood, even if technical implementation details
remain unknown.

### 7.5 Boundaries

Requirement does not:

- Trace application source behavior.
- Implement application changes.
- Invent unresolved business intent.
- Reopen previously confirmed decisions without justification.

### 7.6 Output

Confirmed Requirement.

---

## 8. Trace

### 8.1 Objective

Understand how the existing system behaves before changing it.

Trace answers:

> What happens now?

### 8.2 Investigation Scope

Depending on the engineering problem, Trace may investigate:

- Entry points.
- Execution flows.
- Controllers and services.
- Domain models.
- Persistence mechanisms.
- Configuration.
- Dependencies.
- Extension mechanisms.
- Existing conventions.
- Architectural boundaries.
- Side effects.
- Error handling.
- Relevant historical engineering knowledge.

### 8.3 Evidence-Based Investigation

Trace should distinguish:

- Confirmed source behavior.
- Confirmed runtime behavior.
- Reasonable inference.
- Assumptions.
- Unknowns.

An inferred execution path should not be presented as an observed
runtime result.

Historical knowledge may guide the investigation, but current
implementation-sensitive claims should be checked against current
source evidence.

### 8.4 Root Cause Analysis

Trace should distinguish the underlying cause from its visible
symptoms and contributing factors.

~~~mermaid
flowchart TD
    S["Observed Symptom"]
    E["Collect Evidence"]
    H["Evaluate Possible Causes"]
    R["Establish Supported Root Cause"]
    B["Identify Affected Boundaries"]
    O["Recommend Focused Change"]

    S --> E
    E --> H
    H --> R
    R --> B
    B --> O
~~~

For example, a user interface may appear broken because an
underlying data contract is incorrect.

Changing the presentation might hide the symptom without
correcting the actual problem.

Trace exists to establish enough understanding to avoid
that kind of premature correction.

### 8.5 Requirement Consumption

When an applicable Confirmed Requirement exists, Trace should
consume it as the authoritative behavioral contract.

The absence of a formal Requirement artifact does not
automatically prevent investigation.

An approved problem statement, investigation objective, or
other sufficiently established context may provide the necessary
scope.

### 8.6 Existing Architecture

Trace should identify whether the desired behavior can be
implemented using existing mechanisms.

A new architecture should not be introduced merely because
the agent is unfamiliar with the existing architecture.

### 8.7 Boundaries

Trace does not implement.

If investigation exposes a material decision that cannot be
resolved through technical evidence, return to Clarify.

### 8.8 Output

Trace Report.

A useful Trace Report establishes:

- Existing behavior.
- Supporting evidence.
- Relevant execution paths.
- Architecture boundaries.
- Root cause, where applicable.
- Available implementation approaches.
- Important risks and unknowns.
- Recommended next activity.

---

## 9. Implement

### 9.1 Objective

Apply the smallest approved change that satisfies the confirmed
engineering requirement.

Implement answers:

> What authorized change was applied?

### 9.2 Implementation Principles

Implementation should:

- Preserve existing architecture.
- Follow discovered conventions.
- Reuse appropriate existing mechanisms.
- Remain within approved scope.
- Avoid unrelated refactoring.
- Preserve existing behavior unless change is required.
- Respect project-specific ownership boundaries.

The smallest approved change means the smallest coherent
engineering change that satisfies the requirement.

It does not necessarily mean the fewest lines of code.

### 9.3 Implementation Inputs

Implementation is informed by:

- The confirmed requirement.
- Relevant Trace findings.
- Project instructions.
- The invoked implementation skill.
- Relevant Engineering Memory.
- Current source evidence.

### 9.4 Unexpected Discoveries

Implementation may expose information that was not discovered
during Trace.

~~~mermaid
flowchart TD
    I["Implementation"]
    U{"Material New Uncertainty?"}

    I --> U

    U -->|No| C["Continue Approved Change"]
    U -->|Technical Investigation Required| T["Stop and Recommend Trace"]
    U -->|Business Decision Required| Q["Stop and Recommend Clarify"]
~~~

The agent should not silently invent missing business intent
or expand the authorized implementation scope.

### 9.5 Implementation versus Verification

An implementation report establishes what was changed.

It does not independently establish that the change satisfies
the requirement.

Implementation must not automatically perform the Verify phase.

This distinction creates an explicit opportunity to examine
the change from a verification perspective rather than relying
only on the reasoning that produced it.

### 9.6 Output

Implementation Report.

The report should preserve:

- Implemented behavior.
- Files modified.
- Important implementation decisions.
- Existing mechanisms reused.
- Scope boundaries.
- Known limitations.
- Unresolved issues.
- Recommended next activity.

---

## 10. Verify

### 10.1 Objective

Determine whether the implementation satisfies the requirement
using independently evaluated engineering evidence.

Verify answers:

> Does the implementation satisfy the requirement, and what
> evidence supports that conclusion?

### 10.2 Static-First Verification

Verification begins with available evidence rather than
automatically executing expensive operations.

Initial evidence may include:

- Source inspection.
- Diff inspection.
- Execution-flow reasoning.
- Configuration inspection.
- Contract inspection.
- Architecture inspection.
- Known engineering guardrails.
- Previously available verification evidence.

The verification activity should first determine which
properties are already established and which remain uncertain.

### 10.3 Progressive Evidence Acquisition

When static evidence is insufficient, Verify may progressively
acquire stronger evidence.

~~~mermaid
flowchart TD
    S["Static Inspection"]
    C["Targeted Compilation"]
    R["Targeted Runtime Smoke Check"]
    A["Focused Existing Automated Check"]
    M["Remaining Human Acceptance"]

    S --> C
    C --> R
    R --> A
    A --> M
~~~

This is a preferred evidence progression, not a mandatory
sequence of commands.

Not every change requires every evidence level.

Escalate only when the next check materially reduces an
important confidence gap.

### 10.4 Verification Evidence Ladder

| Evidence | Can Establish | Cannot Automatically Establish |
|---|---|---|
| Static inspection | Source structure, contracts, ownership, scope, static reachability | Compilation or actual runtime behavior |
| Targeted compilation | Compile-time compatibility within the selected build boundary | Runtime initialization or feature acceptance |
| Runtime smoke check | Observed initialization, dependency resolution, or narrow runtime reachability | Complete feature correctness |
| Focused automated check | Behavior exercised by that specific check | All untested behavior or complete regression absence |
| Human acceptance | Observed user workflow and business acceptance within the tested environment | Universal correctness across all environments and scenarios |

Human acceptance belongs primarily to Manual Test.

### 10.5 Verification Cost Principle

Verification should maximize confidence gained relative to
execution cost.

Conceptually:

    Verification Value =
        Material Confidence Gained / Execution Cost

This is an engineering decision principle, not a measured
performance formula.

Before executing a stronger check, determine:

1. What exact property remains unproven?
2. Can existing evidence resolve it?
3. What is the smallest useful check?
4. Is the check deterministic where practical?
5. Is the cost proportionate to the engineering risk?
6. Will the result materially affect the conclusion?

If additional execution does not materially improve the
verification conclusion, it should not be performed merely
for completeness.

### 10.6 Example: Targeted Compilation

Consider a change contained within an application plugin.

An appropriate verification approach may be:

    Inspect the changed source
        ↓
    Inspect affected contracts
        ↓
    Compile the relevant plugin project
        ↓
    Record compilation evidence

A full solution build should not be the automatic default
when the relevant confidence gap can be resolved within
a smaller build boundary.

However, a broader build may be justified when the change
affects contracts or dependencies outside that boundary.

### 10.7 Example: Runtime Initialization

A successful targeted build does not establish that runtime
dependency injection or module initialization succeeds.

If that uncertainty is material, verification may continue:

    Successful targeted compilation
        ↓
    Start an already-built application where appropriate
        ↓
    Observe dependency resolution or module initialization
        ↓
    Record the observed result

This does not require automatically exercising the complete
application through a browser.

### 10.8 Evidence Boundaries

Verification must preserve the distinction between what
was observed and what remains unproven.

    Successful compilation
        !=
    Runtime correctness

    Successful application startup
        !=
    Feature acceptance

    Successful endpoint smoke check
        !=
    Complete integration correctness

    Passing automated check
        !=
    Complete regression absence

A verification report should never imply stronger evidence
than was actually obtained.

### 10.9 Boundaries

Verify must not modify the implementation.

Verify should not automatically perform:

- Full solution builds.
- Broad test suites.
- Broad application execution.
- Exploratory browser workflows.
- Human acceptance testing.
- Creation of new automated tests unless explicitly requested.

When implementation defects are discovered, report them.

A subsequent authorized implementation activity should
perform the correction.

### 10.10 Output

Verification Report.

The report should establish:

- Requirement coverage.
- Evidence inspected.
- Execution performed.
- Confirmed findings.
- Defects and discrepancies.
- What each evidence item establishes.
- What remains unverified.
- Applicable guardrail compliance.
- Recommended next activity.

---

## 11. Manual Test

### 11.1 Objective

Obtain human-observable runtime evidence where required.

Manual Test answers:

> What happens in the actual user-visible workflow?

### 11.2 Responsibilities

Manual testing may evaluate:

- Browser behavior.
- User interaction.
- Visual presentation.
- Runtime integration.
- Environment-specific behavior.
- Operational behavior.
- End-to-end business workflows.
- Acceptance criteria requiring human judgment.

### 11.3 Relationship with Verify

Manual Test should begin from the remaining confidence gaps
identified during Verify.

It should not unnecessarily repeat engineering evidence
already obtained.

For example:

~~~mermaid
flowchart TD
    V["Verify"]

    V --> S["Source and Contract Evidence"]
    V --> B["Targeted Compilation"]
    V --> R["Runtime Initialization"]

    S --> G["Remaining Acceptance Gaps"]
    B --> G
    R --> G

    G --> M["Manual Test"]

    M --> U["User Interaction"]
    M --> W["Business Workflow"]
    M --> A["Visual or Operational Acceptance"]
~~~

Previously obtained evidence may need to be repeated when:

- The evidence is stale.
- The observed environment has changed.
- The previous evidence is insufficient.
- The actual user workflow depends on reproducing it.

### 11.4 Human Observations

Human observations should be preserved as engineering evidence.

A manual test result may record:

- Test environment.
- Preconditions.
- Actions performed.
- Expected behavior.
- Actual behavior.
- Acceptance outcome.
- Discovered issues.
- Remaining limitations.

The framework should not manufacture a successful manual test
result when no human observation has occurred.

### 11.5 Output

Manual Test Plan or Manual Test Result.

A prepared test plan is not equivalent to an executed test.

---

## 12. Document Learning

### 12.1 Objective

Capture important understanding produced by engineering work.

Document Learning answers:

> What did we learn?

### 12.2 Responsibilities

Document Learning should preserve:

- Important discoveries.
- Why existing behavior occurs.
- Reusable execution flows.
- Architecture implications.
- Incorrect assumptions.
- Investigation friction worth avoiding.
- Remaining limitations.
- Useful future investigation paths.

### 12.3 Preserve Understanding, Not Just Activity

A chronological summary might record:

    Inspected the controller.
    Modified the service.
    Built the project.
    Tested the feature.

This describes activity but preserves little reusable
engineering understanding.

A learning document should instead explain:

    The controller delegates ownership of the operation
    to an existing domain service.

    The service performs validation and persistence
    before publishing an application event.

    Bypassing the service would also bypass those
    existing responsibilities.

    Future extensions should preserve the established
    service boundary unless there is a justified reason
    to change it.

The second form preserves understanding that can guide
future engineering decisions.

### 12.4 Understanding Evolution

Where useful, Document Learning should preserve how
understanding changed.

For example:

    Initial assumption
        ↓
    Investigation
        ↓
    Contradicting evidence
        ↓
    Revised understanding
        ↓
    Engineering implication

Incorrect initial assumptions can be valuable when they
explain why a future engineer should avoid a particular
investigation or implementation approach.

### 12.5 Output

Learning Document.

---

## 13. Engineering Memory

### 13.1 Objective

Distill durable technical understanding from completed
engineering work.

Engineering Memory answers:

> What should future engineers remember?

### 13.2 From Evidence to Understanding

~~~mermaid
flowchart TD
    R["Requirements"]
    T["Trace Reports"]
    I["Implementation Reports"]
    V["Verification Reports"]
    M["Manual Test Evidence"]
    L["Learning Documents"]
    X["Execution Transcripts"]

    R --> E["Engineering Memory"]
    T --> E
    I --> E
    V --> E
    M --> E
    L --> E
    X --> E

    E --> F["Future Engineering Activities"]
~~~

Engineering Memory consolidates relevant understanding
from available engineering evidence.

It does not replace the original evidence.

### 13.3 Responsibilities

Engineering Memory should preserve:

- Confirmed technical understanding.
- Reusable engineering patterns.
- Important architectural boundaries.
- Root causes.
- Significant engineering decisions.
- Preventive guardrails.
- Evidence limitations.
- Unresolved questions.

### 13.4 Engineering Memory versus Document Learning

| Document Learning | Engineering Memory |
|---|---|
| Captures meaningful discoveries from engineering work | Consolidates durable understanding across related work |
| May preserve the learning journey | Organizes knowledge for future engineering use |
| Can be specific to a particular investigation | Maintained around a meaningful engineering subject or workstream |
| Preserves useful observations and discoveries | Distills reusable knowledge, decisions, and guardrails |

Both are valuable.

They serve different knowledge responsibilities.

### 13.5 Cumulative Understanding

Engineering Memory is not a chronological task log.

When new evidence becomes available, existing Engineering
Memory should be maintained rather than merely accumulating
another disconnected summary.

Historical engineering artifacts remain available when
detailed supporting evidence is needed.

### 13.6 Output

Engineering Memory.

---

## 14. Phase Completion

A lifecycle phase is complete when its own applicable
responsibilities have been satisfied.

Phase completion does not require resolving every uncertainty
that may exist elsewhere in the engineering lifecycle.

### 14.1 Appropriate Remaining Uncertainty

Some uncertainty belongs to a later activity.

For example:

    Verify establishes successful compilation.
        ↓
    User-visible behavior remains unobserved.
        ↓
    Verify records that evidence boundary.
        ↓
    Manual Test evaluates the actual user workflow.

This is appropriate progression.

### 14.2 Omitted Current-Phase Responsibility

A different situation occurs when the current phase omits
one of its own mandatory responsibilities.

For example:

    Verify has an applicable mandatory architecture check.
        ↓
    The architecture check was not performed.
        ↓
    Verify is incomplete.
        ↓
    The omitted responsibility must not simply be
    transferred to Manual Test.

The distinction is important.

| Situation | Interpretation |
|---|---|
| Evidence belongs to a later phase | Preserve uncertainty and recommend the appropriate phase |
| Current-phase responsibility was omitted | Current phase remains incomplete |
| Current phase discovered a defect | Report the defect and recommend authorized correction |
| Material business intent remains unresolved | Recommend Clarify |
| Additional technical evidence is required | Continue investigation or recommend Trace as appropriate |

### 14.3 Completion Contract

Three components cooperate to establish phase completion.

~~~mermaid
flowchart TD
    L["Lifecycle"]
    S["Invoked Skill"]
    P["Project Instructions"]

    L --> C["Phase Completion Contract"]
    S --> C
    P --> C
~~~

| Component | Responsibility |
|---|---|
| Lifecycle | Defines when the phase is complete |
| Invoked skill | Defines how the phase is performed |
| Project instructions | Define applicable project-specific constraints and guardrails |

These responsibilities should remain separate.

Project-specific rules should not be unnecessarily duplicated
inside the reusable lifecycle methodology.

---

## 15. Explicit Phase Skipping

The lifecycle is structured but not mechanically rigid.

Sequential phases may be skipped when the human engineer
explicitly determines that a phase is unnecessary or its
responsibilities have already been satisfied.

For example:

- An existing confirmed requirement may be reused.
- An applicable previous investigation may provide sufficient
  Trace evidence.
- A documentation-only change may not require application
  runtime testing.

Skipping a phase does not manufacture the evidence that
would normally have been produced by that phase.

If relevant evidence is unavailable, later activities should
preserve that limitation.

Clarify is different because it is conditional.

It does not need to be explicitly skipped when no material
clarification is required.

---

## 16. Correction and Iteration

Engineering work does not always progress in a straight line.

Verification may expose a defect.

Manual testing may reveal a difference between expected and
actual runtime behavior.

Implementation may expose an unresolved business decision.

~~~mermaid
flowchart TD
    T["Trace"]
    I["Implement"]
    V["Verify"]
    M["Manual Test"]
    C["Clarify"]

    T --> I
    I --> V
    V --> M

    V -->|Defect Found| I
    M -->|Technical Investigation Required| T
    M -->|Focused Correction Required| I
    T -->|Material Decision Required| C
    I -->|Material Decision Required| C
~~~

The arrows represent possible human-authorized transitions.

They do not represent automatic execution.

Corrections should preserve the existing engineering context
and focus on the newly established problem.

A failed verification result is useful evidence.

It should not be concealed or overwritten merely to make
the engineering work appear successful.

---

## 17. Engineering Request Contract

### 17.1 Purpose

A Request transfers engineering intent from the reasoning
environment to the execution environment.

It establishes:

- The lifecycle activity.
- The engineering objective.
- Relevant context.
- Authorized scope.
- Constraints.
- Expected outcome.

### 17.2 Explicit Skill Invocation

When an installed engineering skill owns the requested
activity, the Request explicitly invokes that skill.

Example:

~~~text
Use the $trace skill for this task.

# Investigate Existing Delivery Instruction Behavior — Trace

## Objective

Understand how delivery instructions are currently
stored and retrieved.

## Investigation Scope

- Existing entry points.
- Relevant services.
- Persistence mechanisms.
- Existing extension points.

## Constraints

- Do not modify application source.
- Distinguish confirmed findings from inference.
- Follow project artifact conventions.

## Expected Outcome

A Trace Report identifying existing behavior,
architecture boundaries, and relevant evidence.
~~~

The explicit invocation creates a clear execution contract.

~~~mermaid
flowchart LR
    R["Engineering Request"]
    S["Explicit Skill"]
    A["One Lifecycle Responsibility"]

    R --> S
    S --> A
~~~

The skill owns the reusable engineering methodology.

The Request owns the task-specific objective and scope.

### 17.3 Skill Boundaries

Explicit skill invocation does not authorize work outside
that skill's responsibility.

For example:

- `$requirement` must not perform Trace or Implement.
- `$trace` must not Implement.
- `$implement` must not automatically Verify.
- `$verify` must not modify implementation or perform
  human acceptance testing.

If another activity becomes necessary, the agent should
report that need rather than silently invoking another skill.

### 17.4 Artifact Portability

Requests should not unnecessarily redefine workspace
configuration or artifact-location conventions.

When project instructions already establish Request-to-Response
resolution, the Request should defer to those instructions.

Prefer:

    Follow the project AGENTS Request-to-Response
    resolution rules.

Avoid embedding machine-specific absolute output paths
inside reusable engineering Requests.

The log target controls transcript placement.

It does not independently define Response artifact placement.

---

## 18. Engineering Artifact Continuity

Each documented engineering activity produces evidence that
can be reviewed independently of the original AI conversation.

~~~text
Task/
└── Example_Workstream/
    ├── 001_Requirement_Request.md
    ├── 001_Requirement_Response.md
    ├── 001_Requirement_Request_Log.jsonl
    │
    ├── 002_Trace_Request.md
    ├── 002_Trace_Response.md
    ├── 002_Trace_Request_Log.jsonl
    │
    ├── 003_Implement_Request.md
    ├── 003_Implement_Response.md
    ├── 003_Implement_Request_Log.jsonl
    │
    ├── 004_Verify_Request.md
    ├── 004_Verify_Response.md
    ├── 004_Verify_Request_Log.jsonl
    │
    ├── 005_Manual_Test.md
    ├── 006_Learning.md
    └── ENGINEERING_MEMORY.md
~~~

This is an illustrative workspace structure.

Actual naming and placement are governed by project
instructions and workspace conventions.

The three primary engineering artifacts have distinct roles.

| Artifact | Preserves |
|---|---|
| Request | Engineering intent |
| Response | Engineering outcome |
| Execution transcript | Supporting execution history |

Together, they preserve the relationship between what was
requested, what occurred, and what was established.

Transcript preservation depends on the configured automation.

In the current implementation, transcripts may contain cumulative
session history rather than isolated phase-specific execution.

The filename alone does not prove that the transcript contains
only the activity associated with that filename.

---

## 19. Collaboration Between ChatGPT and Codex

The lifecycle coordinates two complementary AI environments.

~~~mermaid
sequenceDiagram
    actor H as Human Engineer
    participant G as ChatGPT
    participant C as Codex
    participant S as Application Source
    participant W as Engineering Workspace

    H->>G: Discuss engineering objective
    G-->>H: Establish understanding and prepare Request

    H->>W: Save Request
    H->>C: Authorize engineering activity

    C->>W: Consume Request and relevant knowledge
    C->>S: Investigate or modify within scope
    C->>W: Preserve engineering Response
    C->>W: Preserve transcript through configured hook

    C-->>H: Report engineering outcome
    H->>G: Review Response and evidence

    G-->>H: Evaluate findings and recommend next activity
~~~

The human engineer controls the handover.

ChatGPT supports reasoning, review, and engineering decisions.

Codex performs authorized engineering activities against
the actual workspace and application source.

The environments are complementary rather than competing.

Independent verification is a distinct engineering activity;
it does not necessarily require a different AI model or
a separate AI platform.

---

## 20. Illustrative Engineering Example

The following example demonstrates how the lifecycle might
be applied to an existing application.

It is a conceptual example, not a report of an executed
engineering demonstration.

### Scenario

An e-commerce application should allow customers to save
delivery instructions for future orders.

### Requirement

Establish the intended behavior:

- Customers can save delivery instructions.
- Saved instructions can be retrieved during checkout.
- Customers cannot access another customer's instructions.
- Existing order processing behavior remains unchanged.

### Trace

Investigate:

- Existing customer profile behavior.
- Checkout execution flow.
- Existing customer-owned persistence mechanisms.
- Authorization boundaries.
- Available extension points.

The investigation may establish that an existing customer
attribute mechanism can satisfy the requirement.

That finding must be supported by actual source evidence
in a real engineering activity.

### Implement

Apply the approved change using the mechanism established
during Trace.

Preserve existing checkout behavior and authorization
boundaries.

Avoid introducing unnecessary infrastructure.

### Verify

Evaluate:

- Requirement coverage.
- Ownership and authorization checks.
- Changed source contracts.
- Architecture compliance.
- Relevant compilation evidence.
- Remaining runtime uncertainty.

### Manual Test

Observe:

1. A customer saves delivery instructions.
2. The customer starts a subsequent checkout.
3. The saved instructions are retrieved.
4. The customer updates the instructions.
5. Another customer cannot retrieve those instructions.
6. Existing checkout behavior remains functional.

### Document Learning

Preserve understanding of:

- The existing customer-owned persistence mechanism.
- Its relationship with checkout.
- Relevant authorization boundaries.
- Why the selected extension approach was appropriate.

### Engineering Memory

Consolidate durable knowledge that may support future
customer preference features.

The engineering value extends beyond the immediate
delivery instruction feature.

The resulting understanding may help future engineers
investigate related requirements without reconstructing
the same architecture from the beginning.

---

## 21. Relationship with Project-Level Knowledge

Engineering Memory concludes the sequential lifecycle
for durable technical understanding.

Project-level knowledge maintenance occurs separately.

~~~mermaid
flowchart TD
    T["Engineering Workstreams"]
    T --> E["Engineering Memory"]

    E --> P["Project Memory"]

    E --> K["Project Knowledge"]
    P --> K
    L["Living Knowledge"] --> K

    P --> C["Future Codex Activities"]
    K --> G["Future ChatGPT Collaboration"]
~~~

### Project Memory

Maintains a project-level mental model and helps future
engineering agents discover relevant detailed knowledge.

It answers:

> What should future engineers understand about this
> project before deciding which knowledge to load?

### Project Knowledge

Synthesizes Engineering Memory, Project Memory, and
Living Knowledge for future ChatGPT collaboration.

These activities are not automatically required after
every individual engineering task.

They are explicit knowledge maintenance activities with
their own responsibilities.

---

## 22. Design Decisions and Trade-offs

### Decision 1 — Separate Trace from Implement

Benefits:

- Reduces premature changes.
- Encourages evidence-based implementation.
- Preserves existing architecture.
- Helps identify root causes before correction.

Trade-offs:

- Additional investigation effort.
- Requires deliberate handover.
- Small changes may not justify a separate full investigation.

### Decision 2 — Separate Implement from Verify

Benefits:

- Creates an explicit verification responsibility.
- Encourages examination of requirement coverage.
- Separates implementation claims from supporting evidence.

Trade-offs:

- Additional engineering activity.
- Verification quality still depends on available evidence
  and the quality of the verification methodology.

### Decision 3 — Use Progressive Verification

Benefits:

- Avoids unnecessary execution.
- Focuses verification on material uncertainty.
- Preserves clear evidence boundaries.

Trade-offs:

- Requires judgment about sufficient evidence.
- An incorrectly selected verification boundary may
  leave important defects undiscovered.

### Decision 4 — Preserve Human Acceptance Separately

Benefits:

- Distinguishes technical evidence from actual user experience.
- Preserves human judgment for visual and business acceptance.
- Avoids manufacturing acceptance from source inspection alone.

Trade-offs:

- Requires human participation.
- Results may depend on environment and test coverage.

### Decision 5 — Separate Learning from Engineering Memory

Benefits:

- Preserves useful discoveries.
- Consolidates durable understanding.
- Supports future engineering work.

Trade-offs:

- Additional knowledge maintenance effort.
- Requires careful distinction between confirmed findings
  and inherited assumptions.

### Decision 6 — Preserve Human Decision Gates

Benefits:

- Explicit engineering authorization.
- Opportunity to review evidence.
- Reduced uncontrolled scope expansion.

Trade-offs:

- Less unattended execution.
- Manual coordination remains necessary.

---

## 23. Limitations

The lifecycle is an engineering methodology rather than
a formal guarantee of software correctness.

Its effectiveness depends on:

- Quality of requirements.
- Completeness of investigation.
- Accuracy of engineering evidence.
- Appropriate verification boundaries.
- Human engineering judgment.
- Correct project configuration.
- Relevant and maintained knowledge.
- Compliance with engineering instructions.

An AI agent may misunderstand instructions, omit required
checks, or produce unsupported conclusions.

Separating engineering phases reduces certain risks,
but does not eliminate them.

Lifecycle completion should therefore be evaluated against
actual evidence rather than the existence of a generated
report alone.

The framework does not currently establish a measured
productivity improvement or guarantee defect-free outcomes.

---

## 24. Conclusion

The Engineering Lifecycle establishes a structured approach
to human-guided AI-assisted software engineering.

Each activity contributes a different form of understanding:

    Clarify
        Resolve material uncertainty.

    Requirement
        Establish intended behavior.

    Trace
        Understand existing behavior.

    Implement
        Apply the authorized change.

    Verify
        Evaluate engineering evidence.

    Manual Test
        Establish human-observable acceptance.

    Document Learning
        Preserve meaningful discoveries.

    Engineering Memory
        Consolidate durable understanding.

The lifecycle is not designed merely to move work from
requirement to implementation.

It is designed to connect engineering intent, execution,
evidence, learning, and future understanding.

A completed engineering task should leave behind more than
a modified application.

It should leave behind knowledge that makes the next
engineering activity better informed.

---

## Related Documentation

- [Project Overview](../README.md)
- [System Architecture](architecture.md)

---

*Understand before changing. Verify before concluding.
Preserve what is worth remembering.*
