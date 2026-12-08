# AI Engineering Workflow — Knowledge Architecture

## 1. Overview

The Knowledge Architecture is designed to preserve engineering
understanding across tasks, conversations, execution sessions,
and the lifetime of a software project.

Its central objective is:

> Future engineering work should begin with accumulated
> understanding rather than repeatedly reconstructing it.

The framework distinguishes between historical evidence,
durable technical understanding, project-level context,
human-maintained knowledge, and synthesized AI context.

Each serves a different responsibility.

Together, they establish a knowledge feedback loop between
human reasoning, engineering execution, and future collaboration.

---

## 2. The Problem with Conventional AI Collaboration

AI-assisted engineering can produce valuable understanding
during a single conversation or execution session.

For example:

- How an unfamiliar application behaves.
- Why an integration fails.
- Which architectural boundary must be preserved.
- Why an apparently reasonable implementation is incorrect.
- Which existing mechanism should be reused.
- What evidence establishes a particular conclusion.

However, that understanding may remain scattered across:

- Chat conversations.
- Agent execution sessions.
- Technical reports.
- Source code.
- Personal notes.
- Investigation logs.

When the next engineering task begins, the engineer or AI
may need to reconstruct knowledge that already exists.

This creates repeated investigation and context preparation.

The problem becomes increasingly significant as the project grows.

---

## 3. Information Accumulation versus Knowledge Accumulation

Preserving information is not the same as preserving understanding.

Consider a project containing:

    100 engineering tasks
    400 engineering reports
    100 execution transcripts
    50 technical notes

All of this information may be valuable.

However, asking an AI agent to consume every document before
performing a new engineering activity is not a sustainable
context-loading strategy.

The challenge is not merely storing more information.

It is determining:

- What remains important?
- What has already been established?
- Which assumptions were disproven?
- Which knowledge is relevant to the current task?
- Where can supporting evidence be found?
- Which conclusions require revalidation?

The Knowledge Architecture addresses these questions through
separation of knowledge responsibilities.

---

## 4. Knowledge Architecture Overview

~~~mermaid
flowchart TD
    subgraph Evidence["Historical Engineering Evidence"]
        R["Requests"]
        S["Responses"]
        X["Execution Transcripts"]
        V["Verification Evidence"]
        M["Manual Test Observations"]
        D["Learning Documents"]
    end

    Evidence --> EM["Engineering Memory"]

    EM --> PM["Project Memory"]

    LK["Living Knowledge"] --> PK["Project Knowledge"]
    EM --> PK
    PM --> PK

    PM --> C["Codex"]
    EM --> C

    PK --> G["ChatGPT"]

    H["Human Engineer"] <--> G
    H --> C

    C --> Evidence
    H --> LK
~~~

The architecture maintains four principal knowledge products:

| Knowledge Product | Primary Responsibility |
|---|---|
| Living Knowledge | Preserve human understanding and exploration |
| Engineering Memory | Preserve durable technical understanding |
| Project Memory | Maintain project orientation and knowledge routing |
| Project Knowledge | Synthesize project understanding for ChatGPT collaboration |

Historical engineering artifacts remain available as supporting
evidence.

The knowledge products do not replace that evidence.

---

## 5. Knowledge Responsibilities

Each knowledge product answers a different question.

| Knowledge Product | Guiding Question |
|---|---|
| Historical Evidence | What happened, and what evidence was obtained? |
| Living Knowledge | What have we understood through exploration and experience? |
| Engineering Memory | What technical understanding should future engineers retain? |
| Project Memory | What should future engineers understand about the project, and where should they look next? |
| Project Knowledge | What accumulated project understanding should inform future AI collaboration? |

The separation is intentional.

A single document attempting to satisfy every responsibility
would become increasingly difficult to maintain, retrieve,
and consume.

---

## 6. Historical Engineering Evidence

### 6.1 Purpose

Historical engineering evidence preserves the original
engineering journey.

It establishes the relationship between engineering intent,
execution, findings, decisions, and outcomes.

### 6.2 Primary Artifacts

~~~text
Task/
└── Example_Workstream/
    ├── 001_Trace_Request.md
    ├── 001_Trace_Response.md
    ├── 001_Trace_Request_Log.jsonl
    ├── 002_Implement_Request.md
    ├── 002_Implement_Response.md
    ├── 002_Implement_Request_Log.jsonl
    ├── 003_Verify_Request.md
    ├── 003_Verify_Response.md
    └── 003_Verify_Request_Log.jsonl
~~~

Each artifact preserves a different aspect of engineering work.

| Artifact | Responsibility |
|---|---|
| Request | Original engineering intent and authorized scope |
| Response | Structured engineering findings and outcomes |
| Execution Transcript | Supporting execution history |
| Verification Evidence | Evidence supporting engineering conclusions |
| Manual Test Observations | Human-observed runtime behavior |
| Learning Document | Meaningful discoveries and understanding evolution |

### 6.3 Evidence Preservation

Historical artifacts should preserve the original engineering
context rather than being continually rewritten to reflect
the latest understanding.

A previous assumption may later be disproven.

The original assumption remains useful historical evidence
because it explains how understanding evolved.

### 6.4 Execution Transcripts

Execution transcripts may contain:

- Investigation commands.
- Source inspection results.
- Intermediate reasoning summaries.
- Tool responses.
- Failed approaches.
- Errors.
- Changes in investigation direction.
- Verification results.
- Final engineering responses.

Transcripts can explain discoveries that were not fully
represented in the final Response.

However, they are not automatically reliable engineering
conclusions.

They may contain incorrect assumptions, irrelevant activity,
sensitive information, or cumulative session history.

### 6.5 Targeted Evidence Retrieval

Large execution transcripts should be treated as searchable
evidence.

They do not need to be replayed sequentially merely to
demonstrate that they were consumed.

Useful reasons to inspect historical transcripts include:

- Resolving contradictions.
- Understanding failed assumptions.
- Recovering omitted evidence.
- Investigating important technical discoveries.
- Understanding changes in engineering direction.
- Recovering verification or runtime observations.
- Identifying recurring engineering failure patterns.

Request and Response artifacts are normally the primary
reconstruction sources.

Execution transcripts provide supporting detail when that
detail materially improves understanding.

---

## 7. Living Knowledge

### 7.1 Purpose

Living Knowledge preserves human understanding accumulated
through research, experience, discussion, and exploration.

Not every valuable discovery originates from a formal
engineering lifecycle.

Some understanding emerges while:

- Discussing business requirements.
- Exploring unfamiliar technologies.
- Comparing architectural approaches.
- Investigating platform capabilities.
- Studying external documentation.
- Reflecting on engineering experience.
- Exploring possible future improvements.

Living Knowledge provides a place for this understanding.

### 7.2 Characteristics

Living Knowledge is:

- Human-directed.
- Continuously evolving.
- Organized around meaningful subjects.
- Independent of individual AI sessions.
- Written for future reuse.

It may contain both confirmed understanding and unresolved
exploration.

These must remain distinguishable.

### 7.3 Documentation Building Blocks

Living Knowledge follows a reusable documentation framework.

| Building Block | Responsibility |
|---|---|
| Requirement | Preserve the original objective or problem |
| Journey | Preserve investigation and understanding evolution |
| Reflection | Explain expectations, discoveries, and incorrect assumptions |
| Essence | Distill reusable knowledge |
| Reference | Preserve concrete technical information |

Not every document requires every building block.

The structure should serve the knowledge being preserved.

### 7.4 Example

An engineer investigates whether an existing application
supports hierarchical product categorization.

The exploration may include:

- Initial expectations.
- Platform documentation.
- Existing architecture.
- Alternative modeling approaches.
- Business implications.
- Advantages and disadvantages.
- Unresolved technical questions.

This understanding may become valuable before any formal
implementation task exists.

Living Knowledge allows that exploration to survive.

### 7.5 Knowledge Status

Living Knowledge may contain:

- Confirmed facts.
- Observations.
- Inferences.
- Hypotheses.
- Proposed architectures.
- Future possibilities.
- Unresolved questions.

A proposed architecture must not become an implemented
architecture merely because it was included in a knowledge
document.

Knowledge synthesis must preserve these distinctions.

### 7.6 Ownership

Living Knowledge is maintained through human-directed
knowledge activities.

It is not automatically rewritten by ordinary engineering
execution.

Its purpose is to preserve understanding that may not fit
within a particular engineering workstream.

---

## 8. Engineering Memory

### 8.1 Purpose

Engineering Memory maintains durable technical understanding
for an active engineering work folder.

It answers:

> What should future engineers understand about this subject
> before performing related engineering work?

Engineering Memory is not a complete historical record.

It is the current maintained understanding derived from
relevant engineering evidence.

### 8.2 Input Architecture

~~~mermaid
flowchart TD
    R["Requirements"]
    T["Trace Reports"]
    I["Implementation Reports"]
    V["Verification Reports"]
    M["Manual Test Observations"]
    D["Learning Documents"]
    X["Relevant Execution Evidence"]
    P["Existing Engineering Memory"]

    R --> E["Engineering Memory"]
    T --> E
    I --> E
    V --> E
    M --> E
    D --> E
    X --> E
    P --> E
~~~

The engineering-memory capability reconstructs understanding
across related engineering activities.

It should consume evidence according to relevance rather
than indiscriminately copying every historical detail.

### 8.3 Knowledge Categories

Engineering Memory distinguishes three important categories.

#### Project Knowledge

Understanding specific to the application or project.

Examples:

- Existing system behavior.
- Domain responsibilities.
- Application architecture.
- Integration ownership.
- Persistence boundaries.
- Business rules.
- Extension mechanisms.

#### Engineering Knowledge

Reusable technical understanding that may apply beyond
the original project.

Examples:

- Dependency management patterns.
- Transaction boundaries.
- Event-driven behavior.
- Idempotency considerations.
- Verification strategies.
- Root cause investigation techniques.

#### Skill Learning

Understanding about the engineering methodology itself.

Examples:

- An investigation approach that repeatedly misses an
  important execution boundary.
- A verification activity that provides insufficient evidence.
- An instruction that creates unintended ambiguity.
- A recurring failure mode in agent execution.

Skill Learning may reveal opportunities to improve the
reusable engineering framework.

However, discovering a skill limitation does not automatically
authorize modification of the skill.

### 8.4 Durable Understanding

Engineering Memory should preserve:

- Current confirmed understanding.
- Understanding evolution.
- Important architecture decisions.
- Runtime discoveries.
- Reusable engineering patterns.
- Relevant limitations.
- Current unknowns.
- Evidence-supported preventive guardrails.
- Next justified engineering direction, when one exists.

Routine execution bookkeeping should remain in historical
evidence unless it reveals a durable engineering lesson.

### 8.5 Understanding Evolution

The evolution of understanding can be more valuable than
the final implementation.

~~~mermaid
flowchart LR
    A["Initial Assumption"]
    I["Investigation"]
    E["Contradicting Evidence"]
    R["Revised Understanding"]
    G["Preventive Guardrail"]

    A --> I
    I --> E
    E --> R
    R --> G
~~~

For example:

    Initial assumption:

    Updating an entity directly should complete the
    corresponding business operation.

    Investigation:

    The existing domain service performs additional
    validation, state transitions, and event publication.

    Revised understanding:

    Entity persistence and business operation completion
    are different responsibilities.

    Engineering implication:

    Future extensions must investigate the existing
    business operation boundary before bypassing it.

This is an illustrative engineering pattern rather than
a finding from a published application demonstration.

The final implementation alone may not preserve this
understanding.

Engineering Memory makes it reusable.

### 8.6 Preventive Guardrails

Engineering Memory should convert meaningful recurring
failure modes into actionable preventive knowledge.

A useful guardrail should explain:

- What failure mode was discovered.
- Why the failure occurs.
- Which engineering boundary is affected.
- What future engineering work should check or avoid.
- Which evidence supports the guardrail.

For example:

Weak guardrail:

    Be careful when updating order status.

Stronger guardrail:

    Before directly updating an order status, inspect the
    existing domain operation responsible for that transition.

    Determine whether the operation also owns validation,
    event publication, inventory changes, or notifications.

    Direct persistence must not be treated as equivalent
    to executing the complete business operation.

The stronger guardrail gives future engineering activities
a concrete investigation responsibility.

Guardrails should be supported by evidence.

They should not be created merely because a hypothetical
failure is imaginable.

### 8.7 Guardrails versus Mandatory Instructions

Engineering Memory may identify preventive guardrails.

However, a knowledge document is not automatically a
mandatory operating instruction.

When a durable project rule should govern future engineering
behavior, it may be promoted into project AGENTS.md through
human approval.

The responsibilities remain distinct:

    Engineering Memory
        Explains the discovery and supporting evidence.

    AGENTS.md
        Establishes mandatory project operating behavior.

This distinction prevents knowledge maintenance from silently
changing engineering governance.

### 8.8 One Memory per Work Folder

The framework maintains one Engineering Memory for a
meaningful active engineering work folder.

~~~text
Task/
└── Example_Workstream/
    ├── Historical Requests
    ├── Historical Responses
    ├── Execution Transcripts
    ├── Learning Documents
    └── ENGINEERING_MEMORY.md
~~~

The exact naming convention is project-specific.

When additional engineering work occurs within the same
subject, the existing Engineering Memory should be updated.

The objective is to maintain the current understanding,
not create another chronological report after every task.

### 8.9 Maintenance Model

~~~mermaid
flowchart TD
    A["Existing Engineering Memory"]
    N["New Engineering Evidence"]

    A --> S["Synthesize Current Understanding"]
    N --> S

    S --> C["Preserve Confirmed Knowledge"]
    S --> R["Revise Outdated Understanding"]
    S --> U["Retain Material Unknowns"]
    S --> G["Update Supported Guardrails"]

    C --> M["Updated Engineering Memory"]
    R --> M
    U --> M
    G --> M
~~~

Updating Engineering Memory may involve:

- Adding newly established knowledge.
- Correcting outdated conclusions.
- Consolidating related discoveries.
- Removing obsolete guidance.
- Preserving meaningful understanding evolution.
- Updating preventive guardrails.
- Revising unresolved questions.

Historical artifacts remain available as supporting evidence.

### 8.10 Active Work Folder Resolution

In the current implementation, the framework uses the
active log target to help identify the Engineering Memory
work folder.

For example:

~~~text
.codex-log-target

Task/Example_Workstream/003_Verify_Request_Log.jsonl
~~~

The corresponding active work folder is:

~~~text
Task/Example_Workstream/
~~~

This connects transcript preservation with workstream-level
knowledge maintenance.

It also introduces a configuration dependency.

An incorrect or stale log target may cause the wrong
Engineering Memory to be selected.

The active work folder should therefore be verified before
knowledge maintenance begins.

### 8.11 Success Criteria

Engineering Memory succeeds when a future engineer can:

- Understand the relevant system behavior.
- Identify important architecture boundaries.
- Avoid previously discovered failure modes.
- Understand why important decisions were made.
- Recognize remaining uncertainty.
- Locate supporting evidence when necessary.
- Continue related work without routinely rereading
  every historical engineering artifact.

---

## 9. Project Memory

### 9.1 Purpose

Project Memory provides a maintained project-level mental
model and knowledge routing layer.

It addresses a problem that emerges after Engineering
Memory begins accumulating.

A large project may eventually contain many Engineering
Memories.

Loading every Engineering Memory into every AI session
would undermine the benefits of knowledge organization.

Project Memory helps future engineering activities identify
which detailed knowledge is relevant.

> Project Memory is the project's map, not the entire territory.

### 9.2 Architecture

~~~mermaid
flowchart TD
    E1["Engineering Memory — Customer"]
    E2["Engineering Memory — Orders"]
    E3["Engineering Memory — Payments"]
    E4["Engineering Memory — Integration"]
    E5["Engineering Memory — Background Processing"]

    E1 --> P["Project Memory"]
    E2 --> P
    E3 --> P
    E4 --> P
    E5 --> P

    P --> A["Project Orientation"]
    P --> M["Engineering Memory Map"]
    P --> B["Cross-Cutting Boundaries"]

    A --> C["Future Engineering Activity"]
    M --> C
    B --> C
~~~

The example domains are illustrative.

Actual project domains emerge from accumulated engineering
understanding.

### 9.3 Project-Level Mental Model

Project Memory should help an engineer understand:

- What the project does.
- Its major functional domains.
- Important system responsibilities.
- Architectural relationships.
- Integration boundaries.
- Extension strategies.
- Important project-level decisions.
- Cross-cutting engineering constraints.
- Current limitations and unknowns.

It should remain substantially smaller than the combined
Engineering Memories.

Detailed implementation knowledge remains owned by the
corresponding Engineering Memory.

### 9.4 Engineering Memory Map

The Engineering Memory Map is a central responsibility
of Project Memory.

It establishes relationships between engineering concerns
and relevant detailed knowledge.

Illustrative example:

| Engineering Concern | Relevant Engineering Memory |
|---|---|
| Customer identity and preferences | Customer Management |
| Order state transitions | Order Lifecycle |
| Payment completion | Payment Processing |
| External system synchronization | Integration Architecture |
| Scheduled operations | Background Processing |
| Cross-system retry behavior | Integration Reliability |

A real Engineering Memory Map should identify the actual
knowledge documents and their locations.

The map allows an agent to discover relevant context
without loading unrelated engineering knowledge.

### 9.5 Cross-Domain Knowledge

Some engineering discoveries affect multiple domains.

For example:

    Order processing
        ↓
    Payment completion
        ↓
    Inventory responsibility
        ↓
    External integration

Individual Engineering Memories may explain each domain.

Project Memory preserves the important relationships
between those domains.

This helps future engineers recognize when an apparently
local change crosses a broader architectural boundary.

### 9.6 Relationship with AGENTS.md

Project Memory and AGENTS.md serve different responsibilities.

| AGENTS.md | Project Memory |
|---|---|
| Defines mandatory operating behavior | Defines the current project mental model |
| Establishes architecture protection rules | Explains important architecture relationships |
| Defines lifecycle and artifact conventions | Routes agents toward relevant knowledge |
| Establishes required guardrails | Identifies significant accumulated understanding |
| Governs execution | Informs execution |

Conceptually:

    AGENTS.md
        = How AI must operate in this project.

    Project Memory
        = What AI should understand about this project.

Neither should unnecessarily duplicate the complete
responsibility of the other.

### 9.7 Progressive Knowledge Consumption

The intended engineering context-loading strategy is:

~~~mermaid
flowchart TD
    A["Project AGENTS.md"]
    P["Latest Project Memory"]
    R["Current Engineering Concern"]
    M["Engineering Memory Map"]
    E["Relevant Engineering Memories"]
    H["Historical Evidence when necessary"]
    S["Current Source Evidence"]

    A --> P
    P --> R
    R --> M
    M --> E
    E --> H
    E --> S
    H --> S
~~~

The agent begins with project operating guidance and
project orientation.

It then selects relevant detailed knowledge.

Historical artifacts are consulted when supporting evidence
or deeper reconstruction is necessary.

Current source evidence is inspected during the appropriate
engineering activity.

### 9.8 Context Efficiency

Consider an illustrative project containing 50 Engineering
Memories.

A new engineering activity concerns payment completion.

Without knowledge routing:

    Load all 50 Engineering Memories.

With Project Memory:

    Load the current Project Memory.
        ↓
    Identify payment-related engineering concerns.
        ↓
    Load the relevant Engineering Memories.
        ↓
    Inspect supporting evidence when necessary.

The number of documents is illustrative.

The framework does not currently claim a measured token
reduction or retrieval accuracy improvement.

The architectural objective is to improve context relevance
while preserving access to detailed understanding.

### 9.9 Versioning

Project Memory uses sequential versioned documents.

~~~text
project_memory/
├── 001_PROJECT_MEMORY.md
├── 002_PROJECT_MEMORY.md
├── 003_PROJECT_MEMORY.md
└── 004_PROJECT_MEMORY.md
~~~

The highest numbered valid version represents the current
Project Memory.

Previous versions remain immutable during normal regeneration.

This preserves the evolution of the project's mental model.

### 9.10 Regeneration Strategy

Project Memory should not automatically be regenerated
after every engineering task.

Regeneration becomes useful when accumulated understanding
has materially changed.

Possible triggers include:

- A significant new engineering domain.
- Important architecture discoveries.
- New cross-domain relationships.
- Important project-level decisions.
- Newly established engineering guardrails.
- Outdated knowledge routing.
- Previously unknown project boundaries becoming understood.

The decision is based on usefulness rather than a fixed
number of completed tasks.

### 9.11 Synthesis Strategy

The original generation methodology synthesizes current
Engineering Memories into a project-level representation.

The evolving implementation also explores incremental
maintenance using:

- The previous Project Memory.
- Newly added Engineering Memories.
- Materially changed Engineering Memories.
- Revalidation of affected project-level relationships.

Incremental maintenance may reduce repeated processing.

However, it introduces the risk of carrying forward
incorrect or outdated understanding.

It should not be treated as equivalent to a complete
revalidation of every underlying knowledge source.

The generation approach and evidence coverage should
remain explicit.

### 9.12 Ownership

Only the project-memory capability should create a new
Project Memory version during normal framework operation.

Ordinary lifecycle activities consume Project Memory
as read-only context.

This prevents a partially verified engineering activity
from directly changing the project's high-level mental model.

### 9.13 Success Criteria

Project Memory succeeds when:

- The broad project architecture is understandable.
- Relevant engineering domains are discoverable.
- Detailed Engineering Memories are easy to locate.
- Unrelated historical context is not routinely loaded.
- Important cross-domain relationships are visible.
- Project-wide decisions remain understandable.
- Assumptions and unknowns remain distinguishable.
- Previous Project Memory versions remain preserved.

---

## 10. Project Knowledge

### 10.1 Purpose

Project Knowledge is a synthesized project source designed
primarily for ChatGPT collaboration.

It addresses a different context problem from Project Memory.

Codex operates against an engineering workspace and can
progressively inspect relevant local documents.

ChatGPT is used primarily for reasoning, business analysis,
architecture discussion, requirements, and engineering review.

It benefits from a consolidated representation of the
project's accumulated understanding.

### 10.2 Input Architecture

~~~mermaid
flowchart TD
    E["Engineering Memory"]
    P["Project Memory"]
    L["Living Knowledge"]

    E --> K["Project Knowledge"]
    P --> K
    L --> K

    K --> C["ChatGPT Project Context"]
    C <--> H["Human Engineer"]
~~~

Project Knowledge combines three maintained knowledge sources.

| Input | Contribution |
|---|---|
| Engineering Memory | Detailed technical understanding and discoveries |
| Project Memory | Project orientation, architecture, and knowledge relationships |
| Living Knowledge | Human understanding, business context, research, and exploration |

Project Knowledge is not simply a renamed Project Memory.

It has a broader synthesis responsibility.

### 10.3 Why Engineering Memory Is a Direct Input

Project Memory intentionally compresses detailed engineering
understanding into a project-level mental model.

If Project Knowledge consumed only Project Memory, important
technical discoveries could be lost through successive
levels of abstraction.

The intended architecture therefore allows Project Knowledge
to consume Engineering Memory directly.

~~~mermaid
flowchart LR
    E["Engineering Memory"] --> P["Project Memory"]
    E --> K["Project Knowledge"]
    P --> K
    L["Living Knowledge"] --> K
~~~

Project Memory provides orientation.

Engineering Memory provides technical depth.

Living Knowledge provides broader human understanding.

### 10.4 Synthesis Responsibilities

Project Knowledge should establish a coherent representation
of the current project.

Depending on available knowledge, it may contain:

- Project purpose.
- Business context.
- System architecture.
- Major functional domains.
- Integration responsibilities.
- Important engineering discoveries.
- Architectural decisions.
- Engineering guardrails.
- Relevant human research.
- Current development landscape.
- Important limitations.
- Unresolved questions.
- Knowledge source information.

The objective is not to concatenate every input document.

It is to synthesize their relevant understanding while
preserving important evidence distinctions.

### 10.5 Primary Consumer

Project Knowledge is primarily designed for ChatGPT.

It supports activities such as:

- Discussing new business requirements.
- Evaluating architecture decisions.
- Preparing engineering Requests.
- Reviewing engineering Responses.
- Identifying relevant previous discoveries.
- Recognizing known project constraints.
- Exploring unresolved questions.

This creates continuity across conversations without
requiring the human engineer to reconstruct the entire
project context manually.

Actual continuity still depends on the collaboration
environment receiving and retrieving the intended document.

### 10.6 Project Memory versus Project Knowledge

| Dimension | Project Memory | Project Knowledge |
|---|---|---|
| Primary consumer | Codex and engineering agents | ChatGPT |
| Main purpose | Orientation and knowledge routing | Consolidated collaboration context |
| Technical detail | Selective project-level abstraction | Broader synthesized understanding |
| Primary inputs | Engineering Memories | Engineering Memory, Project Memory, Living Knowledge |
| Consumption strategy | Discover and load relevant deeper knowledge | Provide maintained project context |
| Versioning | Sequential immutable versions | Stable current filename with archived versions |
| Maintenance owner | project-memory capability | project-knowledge capability |

The distinction is based on consumer responsibilities.

It is not a claim that either AI environment is technically
incapable of consuming the other knowledge product.

### 10.7 Versioning Model

Project Knowledge uses a stable current document filename.

Illustrative structure:

~~~text
project-knowledge/
├── PROJECT_KNOWLEDGE.md
└── archived/
    ├── PROJECT_KNOWLEDGE_v001.md
    ├── PROJECT_KNOWLEDGE_v002.md
    └── PROJECT_KNOWLEDGE_v003.md
~~~

Actual project filenames may include a project identifier.

The current document should identify its version and
underlying knowledge sources.

Previous versions preserve earlier synthesized understanding.

The stable current filename simplifies association with
the intended collaboration environment.

### 10.8 Source Provenance

A synthesized knowledge document should preserve enough
source information to establish where its understanding
originated.

Useful provenance information includes:

- Generation version.
- Generation date.
- Project Memory version consumed.
- Engineering Memory documents consumed.
- Living Knowledge documents consumed.
- Important source limitations.
- Unresolved inconsistencies.

Provenance helps future maintainers investigate outdated
or contradictory conclusions.

It does not automatically prove that every source was
interpreted correctly.

### 10.9 Synchronization versus Consumption

Generating Project Knowledge and making it available to
ChatGPT are separate responsibilities.

~~~mermaid
flowchart TD
    G["Generate Project Knowledge"]
    F["Maintain Current Knowledge File"]
    S["Synchronize or Associate Source"]
    R["Retrieve Relevant Knowledge"]
    U["Use Knowledge in Collaboration"]

    G --> F
    F --> S
    S --> R
    R --> U
~~~

Successful generation does not prove successful synchronization.

Successful synchronization does not prove that the latest
content was retrieved.

Successful retrieval does not prove that the retrieved
knowledge was interpreted correctly.

These are distinct verification boundaries.

### 10.10 Success Criteria

Project Knowledge succeeds when future ChatGPT collaboration
can:

- Understand the project's current architecture.
- Recognize established business and technical context.
- Identify important prior discoveries.
- Respect known engineering boundaries.
- Distinguish confirmed understanding from proposals.
- Preserve unresolved questions.
- Prepare better-informed engineering Requests.

Its effectiveness must ultimately be evaluated through
actual knowledge consumption and collaboration behavior.

---

## 11. Knowledge Abstraction Model

The architecture uses different levels of abstraction.

~~~mermaid
flowchart TD
    H["Historical Evidence<br/>Detailed execution history"]
    E["Engineering Memory<br/>Durable subject-level understanding"]
    P["Project Memory<br/>Project-level mental model and routing"]

    H --> E
    E --> P

    L["Living Knowledge<br/>Human understanding and exploration"]

    E --> K["Project Knowledge<br/>Synthesized collaboration context"]
    P --> K
    L --> K
~~~

Each abstraction removes unnecessary detail for a
particular purpose.

However, the original evidence remains discoverable.

The framework does not assume that every higher-level
document is more authoritative than its underlying sources.

A higher-level document is a maintained representation
of understanding.

Its conclusions remain subject to evidence.

---

## 12. Knowledge Authority

### 12.1 Knowledge Is Not Source Code

Engineering Memory, Project Memory, and Project Knowledge
are accumulated representations of understanding.

They are not substitutes for current source inspection
when implementation behavior matters.

For example:

    Engineering Memory states that an operation is
    owned by a particular service.

    Current source inspection reveals that ownership
    has changed.

    The discrepancy must be investigated.

    Current confirmed evidence takes precedence over
    outdated understanding.

The knowledge should subsequently be corrected through
the appropriate maintenance activity.

### 12.2 Different Forms of Authority

| Information | Relevant Authority |
|---|---|
| Intended business behavior | Confirmed requirements and human decisions |
| Mandatory engineering behavior | Applicable engineering instructions |
| Current implementation behavior | Current source evidence |
| Actual observed runtime behavior | Runtime evidence in the relevant environment |
| Historical engineering decisions | Original engineering artifacts |
| Accumulated technical understanding | Engineering Memory |
| Project orientation | Project Memory |
| Synthesized collaboration context | Project Knowledge |

No single knowledge product establishes every form
of engineering truth.

### 12.3 Conflict Resolution

~~~mermaid
flowchart TD
    C["Knowledge Conflicts with Current Evidence"]
    I["Investigate Discrepancy"]
    D{"Cause Established?"}

    C --> I
    I --> D

    D -->|Yes| R["Revise Current Understanding"]
    D -->|No| U["Preserve Unresolved Conflict"]

    R --> E["Maintain Engineering Memory"]
    E --> P["Regenerate Project Memory when justified"]
    E --> K["Regenerate Project Knowledge when justified"]
    P --> K
~~~

Conflicts should not be silently removed merely to
produce a cleaner knowledge document.

Unresolved conflicts are themselves important knowledge.

---

## 13. Evidence Classification

Knowledge maintenance must preserve the distinction
between different forms of understanding.

| Classification | Meaning |
|---|---|
| Confirmed Fact | Supported by relevant evidence |
| Observation | Something directly observed within a stated context |
| Inference | A conclusion derived from available evidence |
| Assumption | A condition accepted without sufficient confirmation |
| Hypothesis | A possible explanation requiring investigation |
| Proposal | A possible future decision or implementation |
| Unknown | A material question that remains unresolved |

These classifications prevent knowledge synthesis from
manufacturing certainty.

For example:

    Proposal:

    Introduce an event-driven synchronization mechanism.

    Confirmed implementation:

    The synchronization mechanism has been implemented.

    Runtime observation:

    The mechanism successfully processed the observed
    test event in the specified environment.

These are different statements.

One must not automatically become another through
repeated knowledge synthesis.

---

## 14. Knowledge Ownership

Knowledge maintenance is an explicit engineering
responsibility.

| Knowledge Product | Maintenance Owner | Normal Engineering Usage |
|---|---|---|
| Historical artifacts | Corresponding engineering activity | Evidence reference |
| Living Knowledge | Human-directed maintenance | Research and contextual understanding |
| Engineering Memory | engineering-memory capability | Detailed technical understanding |
| Project Memory | project-memory capability | Project orientation and routing |
| Project Knowledge | project-knowledge capability | ChatGPT collaboration context |
| AGENTS.md | Human-authorized instruction maintenance | Mandatory operating guidance |

Ordinary engineering activities should not arbitrarily
rewrite unrelated knowledge products.

For example, an implementation activity may discover
important new technical behavior.

The intended progression is:

~~~mermaid
flowchart TD
    I["Engineering Activity"]
    D["Document Learning"]
    E["Engineering Memory"]
    P["Project Memory Maintenance"]
    K["Project Knowledge Maintenance"]

    I --> D
    D --> E
    E --> P
    E --> K
    P --> K
~~~

These transitions require appropriate authorization.

Project Memory and Project Knowledge maintenance are
not mandatory after every engineering task.

---

## 15. Knowledge Maintenance Lifecycle

### 15.1 Engineering Memory

Engineering Memory evolves when meaningful new evidence
changes understanding within a workstream.

Its maintenance model is:

    Existing understanding
        +
    New engineering evidence
        ↓
    Updated durable understanding

### 15.2 Project Memory

Project Memory evolves when accumulated Engineering Memory
materially changes project orientation or knowledge routing.

Its maintenance model is:

    Accumulated Engineering Memory
        ↓
    Project-level synthesis
        ↓
    New Project Memory version

### 15.3 Project Knowledge

Project Knowledge evolves when the accumulated knowledge
required for ChatGPT collaboration materially changes.

Its maintenance model is:

    Engineering Memory
        +
    Project Memory
        +
    Living Knowledge
        ↓
    Synthesized Project Knowledge
        ↓
    Current collaboration source

### 15.4 Maintenance Cadence

Knowledge maintenance should be driven by meaningful
changes in understanding.

A completed task does not necessarily introduce durable
knowledge.

A minor implementation adjustment may not justify
regenerating every project-level knowledge document.

Conversely, a significant architectural discovery may
justify knowledge maintenance even when no source code
has changed.

---

## 16. Knowledge Workspace Structure

The following structure illustrates how the knowledge
products may be organized.

~~~text
Engineering Workspace/
├── .codex-agents
├── .codex-source
├── .codex-log-target
├── .codex-living-knowledge.codex-source
│
├── Task/
│   ├── Workstream_A/
│   │   ├── Requests
│   │   ├── Responses
│   │   ├── Execution Logs
│   │   └── ENGINEERING_MEMORY.md
│   │
│   └── Workstream_B/
│       ├── Requests
│       ├── Responses
│       ├── Execution Logs
│       └── ENGINEERING_MEMORY.md
│
├── engineering_memory/
│   └── Maintained Engineering Memory documents
│
├── project_memory/
│   ├── 001_PROJECT_MEMORY.md
│   └── 002_PROJECT_MEMORY.md
│
└── project-knowledge/
    ├── PROJECT_KNOWLEDGE.md
    └── archived/

Living Knowledge/
├── Architecture Exploration
├── Business Understanding
├── Technical Research
└── Engineering Reflections

Application Repository/
├── Source Code
├── Tests
└── Application Configuration
~~~

This is a logical example rather than a mandatory
installation layout.

Engineering Memory discovery, storage, and naming are
governed by the applicable project conventions.

A workstream Engineering Memory and a centralized
Engineering Memory collection must not become competing
authoritative copies.

Where both locations exist, their relationship must be
explicitly established.

Living Knowledge may exist outside the engineering
workspace and be resolved through a configuration pointer.

The configuration filenames are custom framework
conventions, not native Codex features.

---

## 17. Illustrative Knowledge Journey

This example demonstrates how knowledge might evolve
through the framework.

It is conceptual and does not represent an executed
public engineering demonstration.

### 17.1 Initial Requirement

An existing e-commerce application needs to synchronize
completed orders with an external system.

### 17.2 Living Knowledge

The human engineer explores:

- External system responsibilities.
- Business expectations.
- Synchronization frequency.
- Failure recovery.
- Duplicate processing risks.
- Possible integration approaches.

Some decisions remain unresolved.

The exploration is preserved as Living Knowledge.

### 17.3 Engineering Trace

The engineering agent investigates:

- Existing order lifecycle.
- Order completion behavior.
- Available integration extension points.
- Existing background processing mechanisms.
- Relevant persistence and transaction boundaries.

The investigation produces a Trace Response and
supporting execution evidence.

### 17.4 Implementation and Verification

The authorized implementation is performed.

Verification evaluates the change against the confirmed
requirement and relevant engineering boundaries.

Manual testing obtains runtime evidence where required.

The engineering journey remains preserved through
historical artifacts.

### 17.5 Document Learning

Important discoveries are documented.

For example, investigation might establish that a
business operation has responsibilities beyond changing
an entity's stored status.

The learning document explains why those responsibilities
matter.

### 17.6 Engineering Memory

Durable technical understanding is consolidated.

Possible knowledge categories include:

- Existing order lifecycle.
- Integration ownership.
- Event publication boundaries.
- Retry behavior.
- Duplicate processing considerations.
- Verification limitations.
- Preventive guardrails.

Only findings supported by actual evidence should be
recorded as confirmed behavior.

### 17.7 Project Memory

The accumulated Engineering Memory introduces or expands
the project's integration domain.

Project Memory updates:

- Project-level integration orientation.
- Cross-domain relationships.
- Relevant architecture boundaries.
- Engineering Memory routing.

### 17.8 Project Knowledge

Project Knowledge synthesizes:

- The human exploration preserved in Living Knowledge.
- Detailed technical findings from Engineering Memory.
- Project-level orientation from Project Memory.

The synthesized document becomes available for future
ChatGPT collaboration.

### 17.9 Future Engineering Activity

A later requirement introduces synchronization of another
business entity.

Instead of beginning without context, the engineer can
reuse:

- Established integration boundaries.
- Existing architectural mechanisms.
- Previous failure modes.
- Relevant guardrails.
- Known verification limitations.

Current behavior still requires appropriate investigation.

The accumulated knowledge provides a better starting
point rather than a substitute for engineering evidence.

---

## 18. Knowledge Feedback Loop

~~~mermaid
flowchart TD
    H["Human Understanding"]
    R["Engineering Requirement"]
    X["Engineering Execution"]
    E["Engineering Evidence"]
    M["Engineering Memory"]
    P["Project Memory"]
    K["Project Knowledge"]
    L["Living Knowledge"]
    F["Future Engineering Collaboration"]

    H --> R
    H --> L
    R --> X
    X --> E
    E --> M
    M --> P

    M --> K
    P --> K
    L --> K

    P --> X
    K --> F
    F --> H
~~~

This feedback loop is the central contribution of the
Knowledge Architecture.

Engineering activities produce more than application changes.

They produce evidence and understanding.

That understanding becomes maintained knowledge.

Maintained knowledge informs future engineering activities.

The objective is cumulative engineering capability.

---

## 19. Knowledge Failure Modes

Knowledge systems introduce their own engineering risks.

### 19.1 Knowledge Staleness

A previously correct conclusion may become outdated
after the application changes.

Mitigation:

- Inspect current source when implementation behavior matters.
- Preserve source provenance.
- Maintain affected Engineering Memories.
- Regenerate higher-level knowledge when justified.

### 19.2 Synthesis Drift

Repeated synthesis may gradually change the meaning of
the original evidence.

For example:

    Possible behavior
        ↓
    Likely behavior
        ↓
    Confirmed behavior

This progression is invalid without new evidence.

Mitigation:

- Preserve evidence classifications.
- Retain meaningful uncertainty.
- Investigate contradictory knowledge.
- Consult original evidence when necessary.

### 19.3 Knowledge Duplication

The same detailed knowledge may be copied into multiple
documents.

Over time, the copies may become inconsistent.

Mitigation:

- Maintain one primary responsibility per knowledge product.
- Preserve detailed understanding in Engineering Memory.
- Use Project Memory for orientation and routing.
- Use Project Knowledge for consumer-specific synthesis.

### 19.4 Incorrect Knowledge Routing

Project Memory may fail to identify a relevant
Engineering Memory.

Mitigation:

- Maintain the Engineering Memory Map.
- Expand context when investigation crosses domains.
- Do not treat routing results as exhaustive.
- Update routing when missing relationships are discovered.

### 19.5 Stale Active Context

An incorrect active log target may associate evidence
or Engineering Memory maintenance with the wrong workstream.

Mitigation:

- Verify the active target.
- Confirm the intended work folder.
- Validate destination boundaries.
- Preserve explicit task identity.

### 19.6 Knowledge Overconfidence

An AI agent may treat a maintained knowledge document
as unquestionably correct.

Mitigation:

- Treat knowledge as context rather than absolute truth.
- Inspect current source during appropriate lifecycle phases.
- Preserve evidence limitations.
- Distinguish historical understanding from current behavior.

### 19.7 Synchronization Failure

A newly generated Project Knowledge document may not
be available to the intended ChatGPT environment.

Mitigation:

- Verify the current source version.
- Inspect source provenance.
- Test retrieval through a fresh collaboration session.
- Distinguish file synchronization from actual consumption.

### 19.8 Uncontrolled Knowledge Growth

Knowledge documents may accumulate unnecessary detail.

Mitigation:

- Promote only durable understanding.
- Keep routine execution details in historical evidence.
- Maintain meaningful document responsibilities.
- Prefer relevance over exhaustive context loading.

---

## 20. Security and Confidentiality

Engineering knowledge can contain sensitive information.

Examples include:

- Proprietary source code.
- Client business requirements.
- Internal system architecture.
- Credentials and configuration.
- Personal information.
- Operational details.
- Sensitive execution transcripts.

Knowledge synthesis does not automatically sanitize
its inputs.

A synthesized document may retain sensitive information
even when the original source is not included.

Public knowledge examples must therefore be reviewed
independently.

The public repository should contain only authorized,
sanitized, or independently constructed demonstration
materials.

The framework does not provide a complete data-loss
prevention or access-control system.

---

## 21. Design Decisions and Trade-offs

### Decision 1 — Preserve Evidence Separately from Understanding

Benefits:

- Historical investigations remain available.
- Current understanding can evolve.
- Incorrect assumptions can be revisited.
- Detailed evidence remains discoverable.

Trade-offs:

- Additional storage.
- Evidence retrieval requires effort.
- Knowledge conclusions may need revalidation.

### Decision 2 — Maintain Engineering Memory by Workstream

Benefits:

- Related discoveries remain consolidated.
- Knowledge can evolve across multiple tasks.
- Future engineering work gains a coherent starting point.

Trade-offs:

- Workstream boundaries must be meaningful.
- Cross-workstream knowledge may require additional routing.
- Incorrect active context can affect maintenance.

### Decision 3 — Introduce Project Memory as a Routing Layer

Benefits:

- Improved project orientation.
- Progressive knowledge consumption.
- Reduced need to load unrelated documents.
- Explicit cross-domain relationships.

Trade-offs:

- Routing must be maintained.
- Relevant knowledge may be omitted.
- Project-level synthesis may become stale.

### Decision 4 — Preserve Living Knowledge Independently

Benefits:

- Human exploration remains valuable before implementation.
- Business understanding is not restricted to source evidence.
- Research and reflection survive individual conversations.

Trade-offs:

- Knowledge may contain unresolved proposals.
- Evidence classifications must be preserved.
- Human-directed maintenance remains necessary.

### Decision 5 — Generate Consumer-Specific Project Knowledge

Benefits:

- ChatGPT receives a broader synthesized project context.
- Human understanding and engineering discoveries are connected.
- Future collaboration can build on accumulated knowledge.

Trade-offs:

- Additional synthesis responsibility.
- Potential loss of nuance.
- Potential knowledge drift.
- Synchronization and retrieval require separate verification.

### Decision 6 — Maintain Explicit Knowledge Ownership

Benefits:

- Reduces unintended knowledge changes.
- Preserves separation of responsibilities.
- Prevents ordinary implementation from silently rewriting
  project-level understanding.

Trade-offs:

- Knowledge maintenance requires explicit activities.
- Updates may not occur immediately.
- Human coordination remains necessary.

---

## 22. Current Implementation Status

The underlying personal engineering environment has
demonstrated the generation and maintenance of:

- Engineering Memory.
- Sequential Project Memory versions.
- Synthesized Project Knowledge.
- Human-maintained Living Knowledge.
- Historical Request and Response artifacts.
- Automated execution transcript preservation.

The knowledge architecture has evolved through practical
engineering work.

However, the following remain areas for continued
verification and improvement:

- Knowledge routing effectiveness.
- Incremental synthesis accuracy.
- Detection of inherited incorrect assumptions.
- Knowledge freshness.
- Source provenance validation.
- Active workstream validation.
- Reliable consumption of current Project Knowledge.
- Measurement of context and investigation savings.

Successful document generation alone does not establish
the effectiveness of the complete knowledge feedback loop.

---

## 23. Future Evolution

Potential future improvements include:

- Automated detection of changed knowledge sources.
- Stronger provenance tracking.
- Knowledge consistency checks.
- Automated identification of outdated routing entries.
- Incremental synthesis validation.
- Improved active-task identification.
- Knowledge retrieval evaluation.
- Knowledge freshness verification.
- Measurement of repeated investigation avoided.
- Reproducible public engineering demonstrations.

Future improvements should preserve the existing separation
between evidence, understanding, governance, and
consumer-specific knowledge.

The architecture is intentionally based on readable
Markdown documents and explicit relationships.

It does not require a vector database, knowledge graph,
or custom retrieval service to establish its core
knowledge responsibilities.

Those technologies may become useful later, but should
be introduced only when they address a demonstrated need.

---

## 24. Evaluating Knowledge Effectiveness

The existence of knowledge documents does not establish
that they are useful.

A meaningful evaluation should examine whether future
engineering activities can:

- Discover relevant previous understanding.
- Avoid unnecessary repeated investigation.
- Recognize known architectural boundaries.
- Identify previously established failure modes.
- Distinguish confirmed behavior from assumptions.
- Locate supporting evidence.
- Detect outdated knowledge.
- Prepare better-informed engineering Requests.

Potential future measurements include:

| Measurement | Purpose |
|---|---|
| Context consumed | Evaluate knowledge-loading efficiency |
| Repeated investigation | Identify whether prior discoveries are reused |
| Knowledge retrieval accuracy | Evaluate routing relevance |
| Guardrail adherence | Evaluate preventive knowledge effectiveness |
| Stale knowledge detection | Evaluate knowledge maintenance quality |
| Evidence traceability | Evaluate whether conclusions remain verifiable |

These are proposed evaluation dimensions.

They are not presented as measured results of the
current framework.

---

## 25. Conclusion

The Knowledge Architecture establishes a structured
approach to cumulative engineering understanding.

Its components have distinct responsibilities.

    Historical Evidence
        Preserves what happened.

    Living Knowledge
        Preserves human understanding and exploration.

    Engineering Memory
        Preserves durable technical understanding.

    Project Memory
        Provides project orientation and knowledge routing.

    Project Knowledge
        Synthesizes understanding for future AI collaboration.

Together, they connect engineering experience with
future engineering capability.

The objective is not to make AI remember everything.

It is to maintain the right understanding, preserve
its evidence, and make it available when it becomes
relevant again.

The framework treats knowledge as an engineering asset.

Like application source, knowledge requires:

- Clear ownership.
- Appropriate structure.
- Evidence.
- Maintenance.
- Versioning.
- Verification.

Engineering work should not repeatedly begin from
an empty context.

It should begin from the best available understanding
of what has already been learned.

---

## Related Documentation

- [Project Overview](../README.md)
- [System Architecture](architecture.md)
- [Engineering Lifecycle](engineering-lifecycle.md)

---

*Preserve evidence. Maintain understanding. Build upon
what has already been learned.*
