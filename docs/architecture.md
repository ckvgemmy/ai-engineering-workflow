# AI Engineering Workflow — System Architecture

## 1. Overview

The AI Engineering Workflow is a human-guided engineering framework
designed to integrate AI collaboration, software engineering execution,
evidence preservation, and persistent project knowledge.

The architecture evolved through practical engineering work rather than
being designed entirely upfront.

Its components were introduced progressively as recurring problems
became apparent during AI-assisted software development.

The central architectural objective is:

> Preserve engineering understanding so that future engineering work
> can build upon previous discoveries.

---

## 2. Problems the Architecture Addresses

### 2.1 Fragmented Engineering Context

AI conversations and execution sessions can contain valuable technical
discoveries.

However, these discoveries may remain scattered across individual
sessions, making them difficult to retrieve and reuse.

A new engineering activity may require reconstructing understanding
that was already established previously.

### 2.2 Mixing Reasoning and Execution

Understanding a problem, deciding what should change, and executing
that change are different engineering responsibilities.

Combining them into a single loosely defined AI activity can lead to:

- Premature implementation.
- Unverified assumptions.
- Unnecessary source modifications.
- Uncontrolled scope expansion.
- Insufficient investigation.
- Difficulty distinguishing decisions from execution outcomes.

### 2.3 Loss of Engineering Evidence

A final implementation does not necessarily explain:

- Why the change was necessary.
- Which alternatives were considered.
- What the original assumptions were.
- Which investigations failed.
- How the root cause was identified.
- What remains unverified.

Preserving only the final code can result in the loss of important
engineering understanding.

### 2.4 Growing Knowledge Repositories

As a project evolves, its engineering documentation grows.

Loading every historical document into every AI session becomes
increasingly inefficient.

A mechanism is needed to organize durable understanding and identify
which knowledge is relevant to the current engineering activity.

### 2.5 Environment Dependency

Engineering instructions, scripts, and knowledge can become tightly
coupled to a particular machine, operating system, or application
repository.

This makes migration, maintenance, and project replication more
difficult.

The framework addresses this through centralized reusable components
and explicit project configuration.

---

## 3. Architectural Principles

The architecture follows these principles:

1. Separate reasoning from execution.
2. Keep humans responsible for engineering decisions.
3. Establish engineering intent before modifying source.
4. Preserve evidence independently of conclusions.
5. Separate reusable methodology from project-specific knowledge.
6. Maintain explicit ownership and modification boundaries.
7. Consume knowledge progressively according to relevance.
8. Preserve uncertainty rather than manufacturing confidence.
9. Automate repetitive operations without automating engineering judgment.
10. Design for portability and long-term maintainability.

---

## 4. System Context

```mermaid
flowchart TD
    H["Human Engineer"] <--> GPT["ChatGPT"]

    GPT --> REQ["Engineering Request"]
    REQ --> CODEX["Codex"]

    FW["Centralized Engineering Framework"] --> CODEX
    FW --> GPT

    CODEX <--> SRC["Application Repository"]

    CODEX --> RESP["Engineering Response"]
    CODEX --> LOG["Execution Transcript"]

    REQ --> EM["Engineering Memory"]
    RESP --> EM
    LOG --> EM

    EM --> PM["Project Memory"]
    PM --> CODEX

    EM --> PK["Project Knowledge"]
    PM --> PK
    LK["Living Knowledge"] --> PK

    PK --> GPT
```

The architecture establishes two cooperating AI environments:

- ChatGPT for reasoning and engineering collaboration.
- Codex for engineering execution.

Both environments are supported by a maintained engineering framework
and project-specific knowledge.

The human engineer remains responsible for determining the next
engineering activity.

---

## 5. Architectural Layers

The framework consists of six cooperating layers.

| Layer | Responsibility |
|---|---|
| Reasoning | Human collaboration, requirements, analysis, and decisions |
| Execution | Source investigation, implementation, and verification |
| Governance | Engineering instructions, skills, and boundaries |
| Workspace | Engineering intent, evidence, and documentation |
| Automation | Repetitive workflow operations |
| Knowledge | Persistent understanding and context reuse |

These are logical responsibility boundaries rather than independently
deployed software services.

---

## 6. Reasoning Layer

### 6.1 Purpose

The reasoning layer supports the human engineer in understanding
problems and making engineering decisions.

ChatGPT is the primary collaboration environment in the current
implementation.

### 6.2 Responsibilities

- Business requirement exploration.
- Problem clarification.
- Architecture discussions.
- Assumption evaluation.
- Engineering requirement preparation.
- Review of investigation findings.
- Review of implementation and verification evidence.
- Identification of the next justified engineering activity.

### 6.3 Design Decision

Reasoning is separated from execution because understanding a problem
does not automatically authorize modifying the system.

The reasoning environment prepares structured engineering intent.

The execution environment operates within that intent.

### 6.4 Human Decision Boundary

ChatGPT may recommend an engineering activity.

The human engineer decides whether that activity should proceed.

The framework does not assume that completing one activity
automatically authorizes the next.

---

## 7. Execution Layer

### 7.1 Purpose

The execution layer performs engineering activities against the actual
application repository and engineering workspace.

Codex CLI is the primary execution environment in the current
implementation.

### 7.2 Responsibilities

- Repository inspection.
- Source tracing.
- Dependency investigation.
- Implementation.
- Build and test execution where applicable.
- Verification.
- Engineering artifact generation.
- Knowledge maintenance.

### 7.3 Execution Context

```mermaid
flowchart TD
    G["Global AGENTS.md"] --> X["Codex"]
    P["Project AGENTS.md"] --> X
    S["Invoked Engineering Skill"] --> X
    R["Current Request"] --> X
    M["Project Memory"] --> X
    E["Relevant Engineering Memory"] --> X

    X <--> SRC["Current Source Evidence"]

    X --> O["Engineering Outcome"]
```

The execution agent receives multiple forms of context.

Each has a different responsibility:

| Context | Responsibility |
|---|---|
| Global instructions | General engineering behavior |
| Project instructions | Project-specific architecture and boundaries |
| Skill | Specialized engineering methodology |
| Request | Current engineering intent and scope |
| Project Memory | Project mental model and knowledge routing |
| Engineering Memory | Relevant durable technical understanding |
| Source evidence | Current implementation behavior |

Historical knowledge informs execution but does not replace
verification against current source and runtime evidence.

---

## 8. Governance Layer

### 8.1 Instruction Architecture

The framework separates general engineering instructions,
project-specific instructions, and specialized engineering methods.

```mermaid
flowchart TD
    G["Global AGENTS.md"]
    P["Project AGENTS.md"]
    S["SKILL.md"]
    R["Request.md"]

    G --> C["Engineering Execution Context"]
    P --> C
    S --> C
    R --> C
```

These components cooperate to establish the current execution context.

The diagram represents logical responsibilities, not a replacement
for the instruction precedence rules of the underlying AI platform.

### 8.2 Global Instructions

Global instructions define reusable engineering principles.

Examples:

- Understand before changing.
- Gather evidence instead of guessing.
- Fix root causes.
- Keep modifications focused.
- State assumptions explicitly.
- Explain important technical decisions.

Global instructions also establish how project-specific instructions
are discovered.

They should remain lightweight and independent of individual projects.

### 8.3 Project Instructions

Project instructions establish the engineering boundaries of a
particular project.

They may define:

- Application architecture.
- Source repository ownership.
- Extension strategies.
- Modification permissions.
- Engineering artifact conventions.
- Project-specific guardrails.
- Knowledge consumption rules.
- Project terminology.

Project instructions prevent generic engineering methods from being
applied without regard to the existing system.

### 8.4 Engineering Skills

Engineering skills encapsulate specialized engineering methodology.

Each skill defines how a particular engineering activity should
be performed.

For example:

- Trace investigates existing behavior.
- Implement executes authorized changes.
- Verify evaluates implementation evidence.
- Engineering Memory consolidates durable technical understanding.

Skills are reusable across projects.

Project-specific architecture should normally remain in project
instructions rather than being embedded in reusable skills.

### 8.5 Request

The current Request establishes the immediate engineering intent.

It defines:

- The problem.
- The requested activity.
- The expected outcome.
- The authorized scope.
- Relevant constraints.

A Request does not replace project instructions or engineering
methodology.

It provides the task-specific context within those boundaries.

---

## 9. Workspace Layer

### 9.1 Separation of Engineering Workspace and Application Source

A central design decision is to maintain engineering artifacts
independently of executable application source.

```mermaid
flowchart LR
    subgraph WS["Engineering Workspace"]
        R["Requests"]
        E["Responses"]
        L["Execution Logs"]
        M["Engineering Knowledge"]
        C["Configuration Pointers"]
    end

    subgraph APP["Application Repository"]
        S["Application Source"]
        T["Tests"]
        B["Build Configuration"]
    end

    C --> APP
    X["Codex"] <--> WS
    X <--> APP
```

The engineering workspace is referred to as Build Specs in the
working environment.

### 9.2 Engineering Workspace Responsibilities

The engineering workspace owns:

- Engineering intent.
- Investigation findings.
- Implementation reports.
- Verification evidence.
- Manual test plans.
- Execution transcripts.
- Engineering Memory.
- Project Memory.
- Project Knowledge.

### 9.3 Application Repository Responsibilities

The application repository owns:

- Executable application source.
- Application tests.
- Build configuration.
- Application dependencies.
- Application-specific deployment configuration.

### 9.4 Benefits

This separation allows:

- Engineering evidence to evolve independently of application code.
- Application repositories to be relocated.
- Reusable engineering methodology to remain independent of a
  particular application.
- Historical understanding to survive repository changes.
- Engineering activities to operate within explicit boundaries.

### 9.5 Trade-offs

The separation introduces additional configuration and coordination.

The execution agent must resolve the correct application repository.

The engineering workspace and source repository must remain
accessible and correctly associated.

The framework addresses these dependencies through project
configuration pointers and a project-aware launcher.

---

## 10. Project Configuration

### 10.1 Configuration Pointers

The framework uses lightweight configuration files to connect
independent resources.

These are custom framework conventions rather than native Codex
configuration features.

| Configuration | Responsibility |
|---|---|
| `.codex-source` | Identify the application source repository |
| `.codex-agents` | Identify authoritative project instructions |
| `.codex-log-target` | Identify the active transcript destination |
| Living Knowledge pointer | Identify the human-maintained knowledge repository |

The exact configuration filenames and discovery behavior are defined
by the corresponding framework components.

### 10.2 Logical Workspace Structure

```text
engineering-workspace/
├── .codex-source
├── .codex-agents
├── .codex-log-target
├── Living Knowledge pointer
├── Task/
├── engineering_memory/
├── project_memory/
└── project-knowledge/
```

The configuration pointers allow these resources to exist in
different physical locations.

### 10.3 Active Engineering Context

The log target has two responsibilities in the current workflow:

1. Determine where the execution transcript is preserved.
2. Identify the active work folder for Engineering Memory.

This creates a convenient connection between engineering execution
and knowledge maintenance.

However, it also introduces coupling.

An outdated log target can direct transcript preservation or
Engineering Memory maintenance toward the wrong task.

The active target must therefore be verified before execution
and task-specific knowledge maintenance.

---

## 11. Engineering Artifact Architecture

### 11.1 Artifact Model

Each documented engineering activity uses three complementary
artifact types.

```text
Task/
└── Example_Workstream/
    ├── 001_Trace_Request.md
    ├── 001_Trace_Response.md
    └── 001_Trace_Request_Log.jsonl
```

### 11.2 Request

The Request preserves engineering intent.

It records what was understood and authorized before execution.

The original Request should remain unchanged during execution.

### 11.3 Response

The Response preserves the structured engineering outcome.

It may contain:

- Confirmed findings.
- Implementation details.
- Verification results.
- Technical decisions.
- Evidence references.
- Assumptions.
- Limitations.
- Blockers.
- Knowledge consumption information.

The intended project contract requires a corresponding Response
for each processed Request, including read-only investigations
and blocked engineering activities.

Writing a Response does not authorize modification of the
engineering target.

### 11.4 Execution Transcript

The execution transcript preserves supporting execution evidence.

Depending on the underlying execution environment, it may contain:

- Submitted instructions.
- Tool calls.
- Tool results.
- Intermediate findings.
- Errors.
- Agent responses.
- Session metadata.

The transcript is not the canonical engineering conclusion.

It is supporting evidence that can be consulted when deeper
understanding is required.

### 11.5 Independent Generation Mechanisms

```mermaid
flowchart TD
    R["Engineering Request"] --> X["Codex"]

    X --> A["Structured Engineering Outcome"]
    A --> RESP["Response.md"]

    X --> H["Stop Hook"]
    T["Active Log Target"] --> H
    H --> LOG["Execution Transcript"]
```

The Response is produced through engineering instructions and
the invoked skill.

The execution transcript is preserved through automation.

A successful transcript capture does not establish that a
Response was generated correctly.

These mechanisms require separate verification.

---

## 12. Automation Layer

### 12.1 Purpose

Automation reduces repetitive operations without transferring
engineering decisions away from the human engineer.

The current framework includes:

- Project-aware execution launcher.
- Execution transcript preservation.
- Keyboard-driven context selection.
- Symbolic-link-based framework distribution.
- Git version control.

### 12.2 Project-Aware Launcher

The launcher resolves the application repository associated
with the current engineering workspace.

```mermaid
flowchart TD
    U["Human starts launcher"] --> W["Current Workspace"]
    W --> P["Read .codex-source"]
    P --> V{"Valid source directory?"}

    V -->|No| F["Report configuration failure"]
    V -->|Yes| C["Launch Codex"]

    C --> S["Engineering Workspace"]
    C --> A["Associated Application Repository"]
```

The launcher establishes the intended working directory and
requests access to the associated source repository.

Actual permissions remain subject to the execution environment's
sandbox and approval configuration.

### 12.3 Execution Transcript Preservation

A Stop Hook preserves the available execution transcript when
an execution turn finishes.

```mermaid
flowchart TD
    C["Codex turn completes"] --> H["Stop Hook"]

    H --> W["Resolve engineering workspace"]
    W --> T["Read active log target"]
    T --> V["Validate destination"]
    V --> S["Read session transcript"]
    S --> L["Preserve transcript"]
```

The current macOS implementation uses Python.

It validates the destination and replaces the target file using
a temporary file in the destination directory.

### 12.4 Cumulative Transcript Behavior

The current implementation preserves cumulative session transcripts.

For example:

```text
First execution turn:

A, B, C

First captured transcript:

A, B, C

Second execution turn:

D, E

Second captured transcript:

A, B, C, D, E
```

This preserves session continuity.

However, it does not provide isolated per-task transcript boundaries.

A stale destination can also cause an earlier transcript to be
replaced unintentionally.

Task-specific segmentation and stronger overwrite protection
remain potential improvements.

### 12.5 Keyboard Automation

Keyboard automation reduces the manual work required to establish
the active engineering context.

The current macOS implementation uses Hammerspoon.

The earlier Windows implementation used AutoHotkey.

The workflow derives the transcript destination from a selected
engineering Request file and updates the workspace log target.

The operating-system-specific mechanism can change without
changing the underlying engineering artifact convention.

---

## 13. Centralized Framework Distribution

### 13.1 Master Framework

The engineering framework is maintained independently of
individual application repositories.

It contains:

- Global instructions.
- Project instructions.
- Reusable engineering skills.
- ChatGPT collaboration guidance.
- Automation scripts.
- Engineering methodology documentation.

### 13.2 Distribution Architecture

```mermaid
flowchart TD
    M["Centralized Framework"]

    M --> G["Global Instructions"]
    M --> P["Project Instructions"]
    M --> S["Engineering Skills"]
    M --> A["Automation Scripts"]
    M --> C["ChatGPT Guidance"]

    G --> L["Local Runtime Configuration"]
    S --> L
    A --> L

    P --> W1["Project A Workspace"]
    P --> W2["Project B Workspace"]

    C --> GPT["ChatGPT Projects"]
```

The working implementation uses symbolic links, configuration
pointers, and explicit script references.

### 13.3 Separation of Responsibilities

| Mechanism | Responsibility |
|---|---|
| Centralized storage | Maintain authoritative framework files |
| Google Drive | Synchronize framework and knowledge files |
| Git | Preserve controlled framework history |
| Symbolic links | Provide local runtime access |
| Configuration pointers | Resolve project-specific resources |

These mechanisms address different problems.

File synchronization does not replace version control.

Version control does not replace runtime configuration.

Runtime configuration does not replace engineering governance.

### 13.4 Portability

The framework was originally used on Windows and subsequently
restored on macOS.

The operating-system-specific components required adaptation.

The engineering methodology, knowledge architecture, and most
instruction documents remained reusable.

This demonstrates the value of separating framework behavior
from platform-specific automation.

---

## 14. Knowledge Layer

### 14.1 Purpose

The knowledge layer transforms accumulated engineering evidence
into reusable understanding.

It addresses the problem of repeatedly reconstructing context
across engineering activities and AI sessions.

### 14.2 Knowledge Architecture

```mermaid
flowchart TD
    H["Historical Engineering Evidence"]

    H --> EM["Engineering Memory"]
    EM --> PM["Project Memory"]

    PM --> X["Engineering Execution"]
    EM --> X

    LK["Living Knowledge"] --> PK["Project Knowledge"]
    EM --> PK
    PM --> PK

    PK --> GPT["ChatGPT Collaboration"]
```

The architecture deliberately maintains different knowledge
products for different responsibilities.

### 14.3 Historical Engineering Evidence

Historical evidence preserves the original engineering journey.

It includes:

- Requests.
- Responses.
- Execution transcripts.
- Verification evidence.
- Manual test observations.

It is valuable when detailed investigation is required.

However, it is not intended to be loaded in full for every
future engineering activity.

### 14.4 Engineering Memory

Engineering Memory consolidates durable technical understanding.

It captures findings that should remain useful beyond the
original engineering task.

Examples include:

- Confirmed system behavior.
- Architecture boundaries.
- Root causes.
- Important technical discoveries.
- Failed assumptions.
- Preventive engineering guardrails.
- Evidence limitations.
- Unresolved questions.

Engineering Memory is maintained at a meaningful engineering
workstream or subject level.

It is not simply a chronological archive of completed tasks.

### 14.5 Project Memory

Project Memory provides a maintained project-level mental model.

It organizes:

- Major system domains.
- Architecture decisions.
- Important engineering boundaries.
- Cross-cutting guardrails.
- Knowledge relationships.
- Relevant Engineering Memory references.

Its primary responsibility is context discovery and routing.

It helps an engineering agent identify which detailed knowledge
should be consulted for the current problem.

### 14.6 Living Knowledge

Living Knowledge preserves human understanding accumulated
outside or alongside formal engineering execution.

It may include:

- Research.
- Business discussions.
- Conceptual models.
- Architecture exploration.
- Technical observations.
- Integration analysis.
- Unresolved questions.

Living Knowledge is not assumed to contain only verified facts.

Its proposals, assumptions, and uncertainties must remain
distinguishable from confirmed engineering behavior.

### 14.7 Project Knowledge

Project Knowledge synthesizes:

- Engineering Memory.
- Project Memory.
- Living Knowledge.

Its primary consumer is ChatGPT.

It provides a curated representation of the current project,
including technical understanding, business context, decisions,
constraints, and unresolved questions.

Project Knowledge is derived from maintained knowledge sources.

It should not replace those underlying sources.

---

## 15. Progressive Context Consumption

### 15.1 Problem

As engineering knowledge grows, loading every historical artifact
into every execution session becomes increasingly inefficient.

Large context does not necessarily produce relevant understanding.

### 15.2 Context Discovery Strategy

```mermaid
flowchart TD
    R["Current Engineering Request"]

    R --> PM["Current Project Memory"]
    PM --> EM["Relevant Engineering Memories"]
    EM --> H["Historical Evidence when necessary"]

    R --> SRC["Current Source Evidence"]
    EM --> SRC
    H --> SRC

    SRC --> O["Evidence-based Engineering Outcome"]
```

The execution agent begins with the current project mental model.

It identifies relevant Engineering Memories.

Historical artifacts are consulted when additional evidence
or understanding is required.

Current source and runtime behavior remain necessary when
validating implementation-sensitive claims.

### 15.3 Benefits

- Reduces unnecessary historical context consumption.
- Makes accumulated engineering knowledge easier to navigate.
- Preserves access to detailed evidence.
- Supports larger and longer-lived engineering projects.
- Encourages relevant rather than indiscriminate context loading.

### 15.4 Limitations

Knowledge routing depends on the quality of maintained memories.

An incomplete or outdated Project Memory may fail to identify
relevant Engineering Memories.

Incorrect inherited understanding can influence future activities.

The framework therefore treats knowledge as maintained context,
not unquestionable truth.

---

## 16. Knowledge Ownership and Modification Boundaries

Each knowledge repository has a distinct maintenance responsibility.

| Repository | Normal Usage | Maintenance Owner |
|---|---|---|
| Historical artifacts | Evidence reference | Corresponding engineering activity |
| Living Knowledge | Human understanding | Human-directed maintenance |
| Engineering Memory | Read relevant understanding | engineering-memory skill |
| Project Memory | Context discovery and routing | project-memory skill |
| Project Knowledge | ChatGPT project context | project-knowledge skill |

Ordinary engineering execution should not arbitrarily rewrite
durable knowledge repositories.

Knowledge maintenance is an explicit activity.

This separation reduces the risk of accidental knowledge changes
during unrelated implementation work.

---

## 17. Knowledge Versioning

### 17.1 Engineering Memory

Engineering Memory is maintained as durable understanding of
a workstream or engineering subject.

Existing understanding is updated when justified by new evidence.

Historical lifecycle artifacts remain available as supporting evidence.

### 17.2 Project Memory

Project Memory uses sequential versioned documents.

```text
project_memory/
├── 001_PROJECT_MEMORY.md
├── 002_PROJECT_MEMORY.md
└── 003_PROJECT_MEMORY.md
```

Previous versions preserve the evolution of project understanding.

The current valid version acts as the active routing layer.

### 17.3 Project Knowledge

Project Knowledge uses a stable current filename and archives
previous versions.

```text
project-knowledge/
├── PROJECT_KNOWLEDGE.md
└── archived/
    ├── PROJECT_KNOWLEDGE_v001.md
    └── PROJECT_KNOWLEDGE_v002.md
```

The current document contains its version and source information.

The stable filename simplifies association with the ChatGPT
collaboration environment.

However, a stable filename does not prove that an external
consumer has refreshed its content.

Source synchronization and retrieval must be verified separately.

---

## 18. Engineering Evidence Model

The framework distinguishes different levels of engineering evidence.

```mermaid
flowchart TD
    A["Assumption or Proposal"]
    B["Source Inspection"]
    C["Implementation"]
    D["Build and Automated Tests"]
    E["Runtime Observation"]
    F["Business Acceptance"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
```

The diagram illustrates different evidence surfaces.

It does not imply that passing one surface automatically proves
the next.

Examples:

- A proposed architecture is not an implemented architecture.
- A source modification is not proof of successful compilation.
- Successful compilation is not proof of deployment.
- Deployment is not proof of correct runtime behavior.
- Runtime behavior is not automatically proof of business correctness.

Engineering conclusions should state which evidence supports them.

Unverified behavior should remain explicitly unverified.

---

## 19. Human-Guided Engineering Flow

```mermaid
sequenceDiagram
    actor Human
    participant GPT as ChatGPT
    participant WS as Engineering Workspace
    participant Codex
    participant SRC as Application Source

    Human->>GPT: Discuss engineering problem
    GPT-->>Human: Clarify understanding and prepare Request
    Human->>WS: Save authorized Request
    Human->>Codex: Invoke requested engineering activity
    Codex->>WS: Read Request and relevant knowledge
    Codex->>SRC: Investigate or modify within scope
    Codex->>WS: Write Response
    Codex->>WS: Preserve execution transcript
    Codex-->>Human: Report outcome
    Human->>GPT: Review engineering findings
    GPT-->>Human: Evaluate next justified activity
```

The human engineer controls the handover between reasoning
and execution.

The workflow does not automatically authorize later engineering
activities.

This preserves explicit decision boundaries.

---

## 20. Knowledge Feedback Loop

```mermaid
flowchart LR
    R["Engineering Intent"]
    X["Engineering Execution"]
    E["Engineering Evidence"]
    M["Durable Understanding"]
    P["Project Understanding"]
    F["Future Engineering Work"]

    R --> X
    X --> E
    E --> M
    M --> P
    P --> F
    F --> R
```

Knowledge maintenance closes the feedback loop.

A completed engineering task can contribute:

- New technical understanding.
- Improved project context.
- Better future investigation.
- Preventive guardrails.
- More informed engineering decisions.

The value of an engineering task therefore extends beyond
its immediate implementation outcome.

---

## 21. Architectural Decisions and Trade-offs

### ADR-001 — Separate Reasoning from Execution

Decision:

Use complementary reasoning and execution environments.

Benefits:

- Clearer engineering intent.
- Explicit execution scope.
- Human decision boundaries.
- Independent review opportunities.

Trade-offs:

- Additional handover effort.
- Context must be transferred deliberately.
- Potential inconsistency between AI environments.

### ADR-002 — Separate Build Specs from Application Source

Decision:

Maintain engineering artifacts independently of executable
application repositories.

Benefits:

- Reusable workspace conventions.
- Independent knowledge maintenance.
- Repository relocation flexibility.
- Clear artifact ownership.

Trade-offs:

- Additional configuration.
- Multiple locations must remain accessible.
- Incorrect source pointers can affect execution.

### ADR-003 — Preserve Response and Execution Transcript Separately

Decision:

Maintain structured engineering outcomes independently of raw
execution evidence.

Benefits:

- Readable engineering conclusions.
- Detailed evidence remains available.
- Investigation history can be revisited.

Trade-offs:

- Additional storage.
- Transcript confidentiality concerns.
- Separate generation mechanisms must be verified.

### ADR-004 — Centralize Reusable Engineering Components

Decision:

Maintain reusable instructions, skills, and automation outside
individual application repositories.

Benefits:

- Reduced duplication.
- Shared methodology.
- Controlled framework evolution.
- Easier project replication.

Trade-offs:

- Centralized changes can affect multiple projects.
- Runtime links and pointers must remain valid.
- Compatibility requires ongoing verification.

### ADR-005 — Separate Knowledge Products by Consumer

Decision:

Maintain Engineering Memory, Project Memory, Living Knowledge,
and Project Knowledge as distinct knowledge products.

Benefits:

- Clear knowledge responsibilities.
- Progressive context consumption.
- Different levels of abstraction.
- Support for human and AI consumers.

Trade-offs:

- Additional maintenance activities.
- Potential synthesis drift.
- Knowledge provenance must be preserved.

### ADR-006 — Preserve Human Decision Gates

Decision:

Do not automatically progress through engineering activities.

Benefits:

- Explicit authorization.
- Opportunity to review evidence.
- Reduced risk of premature implementation.
- Human responsibility remains clear.

Trade-offs:

- Less unattended execution.
- Manual coordination remains necessary.

### ADR-007 — Preserve Cumulative Execution Transcripts

Decision:

Preserve the complete available session transcript rather than
implementing task-specific transcript segmentation.

Benefits:

- Simple implementation.
- Session continuity.
- Preservation of earlier investigation context.

Trade-offs:

- Repeated historical content.
- Larger transcript files.
- Potential unintended replacement of earlier task logs.

This decision reflects the current implementation rather than
a permanent architectural requirement.

---

## 22. Security and Confidentiality Boundaries

Engineering workspaces and execution transcripts may contain
sensitive information.

Potentially sensitive content includes:

- Proprietary source code.
- Client business requirements.
- Internal architecture.
- Credentials and configuration.
- Personal identifiers.
- Operational information.
- Tool outputs.

The framework's artifact conventions do not automatically
sanitize this information.

The public portfolio must therefore remain separate from
private engineering environments.

Public examples should use:

- Non-confidential application source.
- Sanitized engineering artifacts.
- Generic configuration paths.
- Demonstration data.
- Explicitly authorized materials.

The framework should not be interpreted as providing a complete
security or access-control system.

---

## 23. Current Implementation Status

The underlying personal engineering environment has demonstrated:

- Centralized engineering instruction discovery.
- Project-specific configuration resolution.
- Reusable engineering skill discovery.
- Project-aware Codex execution.
- Structured Response generation.
- Automated execution transcript preservation.
- Engineering Memory generation.
- Project Memory generation.
- Project Knowledge generation.
- Restoration of core components across Windows and macOS.

The public repository is a curated representation of that
working environment.

Not every internal component or historical artifact is intended
for publication.

Some behavioral verification remains outstanding, including
selected transcript edge cases, universal Response generation
under read-only constraints, and current Project Knowledge
consumption by the intended ChatGPT environment.

---

## 24. Architectural Limitations

The current architecture is not a fully autonomous engineering
platform.

Important limitations include:

- Human-mediated handover between reasoning and execution.
- Dependence on correctly maintained project configuration.
- Cumulative rather than isolated execution transcripts.
- Potential instruction drift across framework components.
- Potential knowledge synthesis drift.
- Dependence on accurate knowledge routing.
- Dependence on external AI platform behavior.
- Manual review of sensitive engineering artifacts.
- Separate verification of generated knowledge consumption.

These limitations are retained as explicit architectural
considerations rather than hidden behind automation.

---

## 25. Future Evolution

Potential areas of further development include:

- Automated Request and Response handover.
- Stronger active-task validation.
- Task-specific transcript segmentation.
- Improved knowledge provenance validation.
- Automated detection of instruction inconsistencies.
- Context relevance evaluation.
- Knowledge freshness verification.
- Reproducible engineering demonstrations.
- Measurement of workflow effectiveness.

Future improvements should preserve the existing separation
of responsibilities and human engineering decision boundaries.

---

## 26. Conclusion

The AI Engineering Workflow is an architecture for cumulative
engineering understanding.

Its components cooperate to connect:

- Human reasoning.
- Engineering intent.
- AI-assisted execution.
- Engineering evidence.
- Durable technical understanding.
- Maintained project knowledge.

The framework does not attempt to remove the human engineer
from software development.

Instead, it attempts to make human and AI collaboration more
structured, evidence-based, maintainable, and continuous.

The central architectural contribution is the knowledge feedback
loop that allows future engineering work to build upon the
understanding gained during previous engineering activities.

> The engineering task may end, but the understanding should remain.
